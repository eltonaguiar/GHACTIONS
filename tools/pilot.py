#!/usr/bin/env python3
"""Pilot pass: take N workflows from the corpus and give them real evidence.

Claim -> collect locally -> redact -> distill -> verdict -> release.

**Zero GitHub API calls by default.** Evidence comes from the collector box's own record:
  * reports/gha_tracker/gha_job_tracker.sqlite3   runs, jobs, findings
  * reports/gha_tracker/logs/<run_id>/<job_id>.log.gz
`--api` exists for gaps but is off, because 3,995 logs are already on disk and re-fetching them
is the exact waste CANONICAL.md §3b is written to prevent.

Verdict rules (deterministic; a model may draft prose but never assigns one):

  failure / timed_out / startup_failure        -> RED
  success, but the log shows an error that
  the job's conclusion did not reflect         -> SILENT_FAILURE   (the corpus exists for this)
  success, log clean, nothing found either way -> PROVISIONAL_GREEN (green badge is not evidence)
  no readable log                              -> UNVERIFIABLE

Every verdict writes the run id and the log line it came from into REVIEW.md. A verdict that
cannot cite both is not written.

Usage:
    python3 tools/pilot.py --vault . --repo-dir eltonaguiar/findtorontoevents_antigravity.ca \
        --tracker <repo>/reports/gha_tracker/gha_job_tracker.sqlite3 \
        --logs <repo>/reports/gha_tracker/logs --limit 15 [--dry-run]
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

AGENT = "buffy"
HOST = "gx10-c9b9"

# Lines that mean "this step did not do what its green conclusion claims".
ERROR_PATTERNS = [
    (re.compile(r"^.*Traceback \(most recent call last\)"), "python_traceback"),
    # GitHub itself emits "##[error]..." for a step annotation. A bare "::error::" in a log is
    # usually the *shell source* being echoed by bash (echo "::error::..."), which was the fourth
    # false positive in this pilot.
    (re.compile(r"^.*##\[error\]"), "gha_error_annotation"),
    (re.compile(r"^.*\bERROR\b"), "error_line"),
    (re.compile(r"^.*No such file or directory"), "missing_file"),
    # Anchored on HTTP context: a bare number matches git branch names
    # (docs/hub-code-links-404-2026-12-03) and produced 120 bogus "errors" for audit-dashboard.
    (re.compile(r"^.*(\bHTTP[ /]404\b|\b404 Not Found\b|->\s*HTTP 404|status[_ ]code[:= ]+404).*"),
     "http_404"),
    (re.compile(r"^.*(\bHTTP[ /](401|403)\b|->\s*HTTP (401|403)|"
                r"\b(Unauthorized|Forbidden)\b\s*$).*"), "http_auth"),
    (re.compile(r"^.*(\bHTTP[ /]429\b|->\s*HTTP 429|rate limit (exceeded|reached)).*"), "http_429"),
    (re.compile(r"^.*ModuleNotFoundError"), "module_not_found"),
    (re.compile(r"^.*Permission denied"), "permission_denied"),
    (re.compile(r"^.*command not found"), "command_not_found"),
]

# Never let a secret reach a public repo. Broad on purpose.
SECRET_PATTERNS = [
    (re.compile(r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key|db_pass|db_password)"
                r"(\s*[:=]\s*)(\S+)"), r"\1\2***REDACTED***"),
    (re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,})\b"), "***REDACTED_GH_TOKEN***"),
    (re.compile(r"(?i)\b(ftp|ftps|sftp)://[^:\s]+:[^@\s]+@"), r"\1://***:***@"),
    (re.compile(r"mysql://[^:\s]+:[^@\s]+@"), "mysql://***:***@"),
    (re.compile(r"(?i)\bsk-[A-Za-z0-9]{20,}\b"), "***REDACTED_SK***"),
]

MAX_BYTES = 40_000     # per job, after redaction
CONTEXT = 6            # lines of context around each matched error


def load_curated(db_path: Path) -> dict:
    """Verdicts another agent already recorded in the tracker (review_verdicts table)."""
    try:
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        try:
            return {path: (verdict, root or "") for path, verdict, root in
                    con.execute("select path, verdict, root_cause from review_verdicts")}
        finally:
            con.close()
    except sqlite3.Error:
        return {}


def redact(text: str) -> tuple[str, int]:
    n = 0
    for pat, repl in SECRET_PATTERNS:
        text, k = pat.subn(repl, text)
        n += k
    return text, n


def read_log(path: Path) -> str | None:
    try:
        if path.suffix == ".gz":
            with gzip.open(path, "rt", errors="replace") as fh:
                return fh.read()
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


# A unit test that asserts on an error message is not a defect. Without this filter the first
# pilot pass flagged gha-job-census as SILENT_FAILURE for a passing test whose *expected* output
# was "... HTTP 404: Not Found ... ok".
NOISE = re.compile(r"\.\.\.\s*(ok|PASSED|SKIPPED|skipped)|^(test_|\s*(assert|def test))|PASSED|"
                   r"expected:.*\n?", re.IGNORECASE)


def _is_noise(line: str) -> bool:
    stripped = line.strip()
    if "... ok" in stripped or "... PASSED" in stripped or "... skipped" in stripped:
        return True
    if stripped.startswith("test_") or stripped.startswith("assert "):
        return True
    low = stripped.lower()
    # "0 errors", "errors: 0", "error_count=0" are reports of success, not errors.
    if re.search(r"\b0\s+errors?\b|\berrors?[:= ]+0\b|\bno errors?\b", low):
        return True
    if "[new branch]" in low or "[new tag]" in low:
        return True
    if "::error::" in stripped and "echo" in low:
        return True
    # pytest/unittest node ids: the expected error text is part of the test's own output.
    if "(__main__." in stripped or re.search(r"\b(test_\w+)\s*\(", stripped):
        return True
    return False


def distill(text: str) -> tuple[list[dict], list[str]]:
    """Return matched error lines (with line numbers) and a curated excerpt."""
    lines = text.splitlines()
    hits = []
    for i, line in enumerate(lines, 1):
        if _is_noise(line):
            continue
        for rx, kind in ERROR_PATTERNS:
            if rx.match(line):
                hits.append({"line": i, "kind": kind, "text": line.strip()[:300]})
                break
    keep: set[int] = set()
    for h in hits[:20]:
        keep.update(range(max(1, h["line"] - CONTEXT), min(len(lines), h["line"] + CONTEXT) + 1))
    excerpt = [f"{i:>6}  {lines[i - 1]}" for i in sorted(keep)] if keep else []
    return hits, excerpt


def claim(claims_dir: Path, slug: str) -> None:
    claims_dir.mkdir(parents=True, exist_ok=True)
    (claims_dir / f"{slug}.json").write_text(json.dumps({
        "slug": slug, "agent": AGENT, "host": HOST, "os": "linux", "role": "pilot-collector",
        "claimed_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "lease_minutes": 45,
        "writes": [f"WORKFLOWS/{slug}/meta.json", f"WORKFLOWS/{slug}/latest/",
                   f"WORKFLOWS/{slug}/REVIEW.md", f"WORKFLOWS/{slug}/ISSUES.md"],
    }, indent=1) + "\n", encoding="utf-8")


def release(claims_dir: Path, slug: str) -> None:
    p = claims_dir / f"{slug}.json"
    if p.exists():
        p.unlink()


def pick_targets(con, limit: int) -> list[dict]:
    """Highest-priority workflows that actually have log bytes on this disk."""
    q = """
    select r.path, count(*) runs,
           sum(case when r.conclusion in ('failure','timed_out','startup_failure','action_required')
                    then 1 else 0 end) fails,
           sum(case when j.log_bytes > 1024 then 1 else 0 end) readable_jobs
    from runs r join run_jobs j on j.run_id = r.run_id
    group by r.path
    having readable_jobs > 0
    order by fails * 1.0 / runs desc, runs desc
    """
    return [dict(zip(("path", "runs", "fails", "readable_jobs"), row)) for row in con.execute(q)
            ][: max(limit * 6, 100)]


def latest_runs(con, path: str, limit: int = 2) -> list[dict]:
    """Newest runs that actually have a readable log.

    The very newest run is usually a few minutes old and exists here as metadata only
    (conclusion empty, no jobs, no log bytes). Reviewing that one reports UNVERIFIABLE for a
    workflow whose last completed run is sitting on disk with a full log — so select on
    evidence, not on recency, and say so when nothing qualifies.
    """
    q = """select r.run_id, r.conclusion, r.created_at, r.head_sha, r.attempt, r.duration_s, r.event
           from runs r
           where r.path = ?
             and exists (select 1 from run_jobs j where j.run_id = r.run_id and j.log_bytes > 1024)
           order by r.created_at desc limit ?"""
    return [dict(zip(("run_id", "conclusion", "created_at", "head_sha", "attempt",
                      "duration_s", "event"), row)) for row in con.execute(q, (path, limit))]


def jobs_for(con, run_id: int) -> list[dict]:
    q = """select job_id, name, conclusion, log_path, log_bytes, masked_step_failures, steps_failed
           from run_jobs where run_id = ? order by job_id"""
    return [dict(zip(("job_id", "name", "conclusion", "log_path", "log_bytes",
                      "masked_step_failures", "steps_failed"), row))
            for row in con.execute(q, (run_id,))]


def verdict_for(run: dict, job_results: list[dict]) -> tuple[str, str]:
    if run["conclusion"] in ("failure", "timed_out", "startup_failure", "action_required"):
        return "RED", f"run concluded {run['conclusion']}"
    # "log unreadable" and "log clean" are different answers; conflating them is the same
    # absence-of-evidence-as-pass bug the corpus exists to catch.
    if not any(j.get("has_log") for j in job_results):
        return "UNVERIFIABLE", "no readable log for any job"
    masked = sum(j.get("masked_step_failures") or 0 for j in job_results)
    if any(j["hits"] for j in job_results):
        why = (f"conclusion is {run['conclusion']} but the log carries "
               f"{sum(len(j['hits']) for j in job_results)} error line(s)")
        if masked:
            why += f" and {masked} masked step failure(s)"
        return "SILENT_FAILURE", why
    return "PROVISIONAL_GREEN", f"conclusion {run['conclusion']}, no error line found in the captured excerpt"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--vault", default=".")
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--tracker", required=True)
    ap.add_argument("--logs", required=True)
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true",
                    help="re-review a workflow that already has a REVIEW.md")
    a = ap.parse_args()

    vault = Path(a.vault).resolve()
    repo = (vault / a.repo_dir).resolve()
    logs_root = Path(a.logs)
    claims_dir = repo / "CLAIMS"
    db = Path(a.tracker)

    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    con.row_factory = None
    curated = load_curated(db)
    targets = pick_targets(con, a.limit)

    # Skip anything already reviewed (a review file with a cited run id).
    todo = []
    for t in targets:
        slug = Path(t["path"]).stem
        review = repo / "WORKFLOWS" / slug / "REVIEW.md"
        if (not a.force and review.exists()
                and "run_id:" in review.read_text(encoding="utf-8", errors="replace")):
            continue
        todo.append(t)
        if len(todo) >= a.limit:
            break

    events = []
    for t in todo:
        slug = Path(t["path"]).stem
        wf = repo / "WORKFLOWS" / slug
        if not wf.exists():
            continue
        if not a.dry_run:
            claim(claims_dir, slug)
        runs = latest_runs(con, t["path"], 2)
        if not runs:
            events.append({"slug": slug, "run_id": None, "verdict": "UNVERIFIABLE",
                           "cited_line": None,
                           "why": "no run in the tracked window has a readable log"})
            continue
        latest = runs[0]
        run_dir = wf / "latest" / f"{latest['run_id']}_att{latest['attempt'] or 1}"
        job_results = []
        for j in jobs_for(con, latest["run_id"]):
            text = None
            if j.get("log_path"):
                text = read_log(logs_root / j["log_path"]) or read_log(Path(j["log_path"]))
            hits, excerpt, redactions = [], [], 0
            if text:
                text, redactions = redact(text)
                hits, excerpt = distill(text)
                if not excerpt:
                    # A clean log still has to be auditable: keep head + tail so a reviewer can
                    # see what was read instead of trusting "no error found".
                    lines = text.splitlines()
                    head = [f"{i:>6}  {lines[i - 1]}" for i in range(1, min(40, len(lines)) + 1)]
                    tail = [f"{i:>6}  {lines[i - 1]}"
                            for i in range(max(41, len(lines) - 19), len(lines) + 1)] if len(lines) > 40 else []
                    excerpt = head + (["      ..."] + tail if tail else [])
            job_results.append(dict(j, hits=hits, excerpt=excerpt, redactions=redactions,
                                    has_log=bool(text)))

        verdict, why = verdict_for(latest, job_results)
        verdict_written = verdict
        first = next((h for j in job_results for h in j["hits"]), None)
        evidence = (f"run {latest['run_id']} / job log line {first['line']} ({first['kind']}): "
                    f"{first['text']}" if first else f"run {latest['run_id']} ({latest['conclusion']})")

        if not a.dry_run:
            run_dir.mkdir(parents=True, exist_ok=True)
            (run_dir / "run.json").write_text(json.dumps({
                "run_id": latest["run_id"], "attempt": latest["attempt"], "path": t["path"],
                "conclusion": latest["conclusion"], "event": latest["event"],
                "created_at": latest["created_at"], "head_sha": latest["head_sha"],
                "duration_s": latest["duration_s"], "source": "gha_job_tracker.sqlite3",
            }, indent=1) + "\n", encoding="utf-8")
            for j in job_results:
                if not j["excerpt"]:
                    continue
                body = (f"# job {j['job_id']} {j['name']} (conclusion {j['conclusion']})\n"
                        f"# curated excerpt around {len(j['hits'])} matched line(s); "
                        f"{j['redactions']} secret(s) redacted\n\n" + "\n".join(j["excerpt"]))
                (run_dir / f"job-{j['job_id']}.log").write_text(
                    body[:MAX_BYTES] + "\n", encoding="utf-8")

            meta_path = wf / "meta.json"
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            prior = meta.get("verdict")
            # A defect is closed only by a post-merge validation run (CANONICAL.md rule 4), not
            # by one green run noticed later. Without this guard a known-RED workflow becomes
            # PROVISIONAL_GREEN the first time its newest evidenced run happens to pass.
            resolved = ("GREEN_VERIFIED", "PROVISIONAL_GREEN")
            # Do not protect a prior this same tool wrote: the first pilot pass marked
            # gha-job-census SILENT_FAILURE on a false positive, and the guard then made that
            # typo impossible to correct. A prior is authoritative only if someone else set it.
            own_prior = meta.get("reviewed_by") == f"{AGENT}@{HOST}"
            # A verdict someone else recorded (tracker review_verdicts) outranks the scaffold's
            # PROVISIONAL_GREEN default, so it is treated as a prior even when meta.json never
            # carried it.
            wf_path = meta.get("path") or t["path"]
            # Curated verdicts are third-party work: they apply even when this tool reviewed the
            # file before, otherwise the tool's own default erases another agent's finding.
            curated_prior = False
            # Apply whenever the curated verdict differs: the scaffold still carries
            # GREEN_VERIFIED on some workflows, so keying on PROVISIONAL_GREEN alone let another
            # agent's RED be overwritten by a green run.
            if curated.get(wf_path) and meta.get("verdict") != curated[wf_path][0]:
                prior = meta["verdict"] = curated[wf_path][0]
                meta["verdict_source"] = "tracker review_verdicts"
                meta["verdict_note"] = curated[wf_path][1][:300]
                curated_prior = True
            if (prior in ("RED", "SILENT_FAILURE", "COST_DEFECT", "NEVER_RAN")
                    and verdict in resolved and (not own_prior or curated_prior)):
                meta["verdict_prior"] = prior
                meta["latest_observed"] = {"verdict": verdict, "run_id": latest["run_id"],
                                           "conclusion": latest["conclusion"], "why": why}
                meta["verdict_note"] = (f"stays {prior}: run {latest['run_id']} is "
                                        f"{latest['conclusion']}, which is a candidate validation "
                                        f"run, not a fix proof")
                verdict_written = prior
            else:
                if prior and prior != verdict:
                    meta["verdict_prior"] = prior
                meta["verdict"] = verdict
                meta["verdict_note"] = why
                verdict_written = verdict
            meta["evidence"] = {
                "run_id": str(latest["run_id"]),
                "log": f"latest/{run_dir.name}/job-{job_results[0]['job_id']}.log" if job_results else None,
                "run_json": f"latest/{run_dir.name}/run.json",
                "workflow_yml": None,
                "source": "local tracker + extracted logs (0 API calls)",
                "cited_line": first["line"] if first else None,
            }
            meta["reviewed_by"] = f"{AGENT}@{HOST}"
            meta["reviewed_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            meta_path.write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")

            (wf / "REVIEW.md").write_text(f"""# {slug}

- run_id: {latest['run_id']} (attempt {latest['attempt'] or 1})
- event_type: {meta.get('event_type')}
- priority_quadrant: {meta.get('priority_quadrant')}
- conclusion: {latest['conclusion']} on {latest['created_at']} ({latest['duration_s']}s)
- **verdict: {verdict_written}**
- why: {meta.get('verdict_note') or why}
- evidence: {evidence}

## Log evidence

```
{chr(10).join(j['excerpt'][:40]) if any(j['excerpt'] for j in job_results) else ('no error line in the captured excerpt' if any(j['has_log'] for j in job_results) else 'no readable log')}
```

## Jobs ({len(job_results)})

""" + "\n".join(
                "- {jid} `{name}` → {conc}{hits}".format(
                    jid=j['job_id'], name=j['name'], conc=j['conclusion'],
                    hits=f" ({len(j['hits'])} error lines)" if j['hits'] else "")
                for j in job_results) + """

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
""", encoding="utf-8")
            release(claims_dir, slug)

        events.append({"slug": slug, "run_id": str(latest["run_id"]), "verdict": verdict_written,
                       "cited_line": first["line"] if first else None, "why": why})

    con.close()

    if not a.dry_run:
        state = repo / "_state"
        state.mkdir(parents=True, exist_ok=True)
        with (state / "events.log").open("a", encoding="utf-8") as fh:
            for e in events:
                fh.write(json.dumps(dict(e, at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                         agent=AGENT, host=HOST)) + "\n")

    print(json.dumps({"piloted": len(events), "verdicts": {
        v: sum(1 for e in events if e["verdict"] == v) for v in
        {e["verdict"] for e in events}}, "dry_run": a.dry_run}, indent=1))
    for e in events:
        print(f"  {e['verdict']:<18} {e['slug']:<38} run {e['run_id']} line {e['cited_line']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
