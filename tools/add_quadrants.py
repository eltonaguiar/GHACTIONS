"""Add event_type, priority_quadrant and P0/P1/P2 flags to every corpus meta.json.

Values are derived from measured data, never typed by hand. Three sources, in order of
authority:

  1. --tracker  SQLite run/job DB (reports/gha_tracker/gha_job_tracker.sqlite3).
                Real run count, failure rate and mean duration per workflow path.
  2. cost block already in meta.json (Actions usage export).
  3. nothing -> quadrant "Q?" (unknown), never Q4.

Why this replaces the previous version
--------------------------------------
* The old script hardcoded a Windows path (``C:\\Users\\zerou\\...``) so it only ever ran on one
  machine. The corpus path is now a CLI argument.
* The old script had no minimum sample size. 50 workflows that had run 1-4 times were labelled
  **Q4 = "low value, consider retiring"** — e.g. ``algorithm-competition-refresh`` had 1 run and
  0% failures. A workflow that ran once is not low value; it is *unmeasured*. Those are now Q?
  with a reason, so nobody retires a workflow on a sample of one.
* Flags carry ``file:line``. A flag without a line number is an opinion, and the fleet has already
  spent PRs on flags that were stale (§ AGENT_PROMPT.md).

Usage:
    python3 tools/add_quadrants.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca \
        --workflows-dir <target-repo>/.github/workflows \
        --tracker reports/gha_tracker/gha_job_tracker.sqlite3 \
        [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path

# Thresholds are explicit and printed: "high" without a number is decoration.
#
# `runs` is NOT comparable across sources: the usage export window covers months (ci-tests: 849
# runs) while the local tracker keeps a short window (~35 runs max). Applying the export's
# runs >= 100 to tracker data scores every workflow "low runs", which silently deletes Q1/Q2.
# So the run threshold is taken per source: the 75th percentile of measured runs in that same
# source, floored at MIN_RUNS. A workflow is "high runs" if it runs more than three quarters of
# its measured peers, measured the same way.
FAIL_HIGH_PCT = 10.0  # percent of runs that did not succeed
MIN_RUNS = 5          # below this a rate is not a rate
HIGH_RUNS_PERCENTILE = 0.75

BAD_CONCLUSIONS = ("failure", "timed_out", "startup_failure", "action_required")


def event_type(triggers):
    t = set(triggers or [])
    for name in ("schedule", "repository_dispatch", "workflow_run", "pull_request",
                 "push", "workflow_dispatch", "workflow_call"):
        if name in t:
            return name
    return "unknown"


def high_runs_threshold(run_counts: list[int]) -> int:
    """75th percentile of measured runs within one source, floored at MIN_RUNS."""
    vals = sorted(n for n in run_counts if n and n >= MIN_RUNS)
    if not vals:
        return MIN_RUNS
    idx = min(len(vals) - 1, int(len(vals) * HIGH_RUNS_PERCENTILE))
    return max(MIN_RUNS, vals[idx])


def quadrant(failure_pct, runs, runs_high):
    """Q1 fix first, Q2 cost watch, Q3 intermittent, Q4 genuinely low, Q? unmeasured."""
    if failure_pct is None or runs is None:
        return "Q?", "no usage data"
    if runs < MIN_RUNS:
        return "Q?", f"sample too small (n={runs} < {MIN_RUNS}) - not evidence of low value"
    hi_f = failure_pct >= FAIL_HIGH_PCT
    hi_r = runs >= runs_high
    if hi_f and hi_r:
        return "Q1", f"failure {failure_pct:.1f}% >= {FAIL_HIGH_PCT}% and runs {runs} >= {runs_high} (p75 of source)"
    if not hi_f and hi_r:
        return "Q2", f"failure {failure_pct:.1f}% < {FAIL_HIGH_PCT}% but runs {runs} >= {runs_high} (p75 of source)"
    if hi_f and not hi_r:
        return "Q3", f"failure {failure_pct:.1f}% >= {FAIL_HIGH_PCT}% on runs {runs} < {runs_high} (p75 of source)"
    return "Q4", f"failure {failure_pct:.1f}% < {FAIL_HIGH_PCT}% and runs {runs} < {runs_high} (p75 of source)"


# ------------------------------------------------------------------ static flags
def _lines(text):
    return text.splitlines()


def _is_comment(line: str) -> bool:
    """Pure comment line: optional indent/backtick/quote, then '#'.

    Covers YAML comments and comment text embedded in a JS/template string
    (e.g. a backtick-quoted ``# git push --force-with-lease`` instruction).
    """
    s = line.lstrip().lstrip("`\"'").lstrip()
    return s.startswith("#")


def _is_echo(line: str) -> bool:
    """Echo-only line: the dangerous-looking text is printed, not executed.

    Handles a bare ``echo ...`` command in a run block as well as the YAML
    forms ``run: echo ...`` and ``- run: echo ...``.
    """
    s = line.strip()
    if s.startswith("- "):
        s = s[2:].lstrip()
    if s.startswith("run:"):
        s = s[4:].lstrip().lstrip("|>").lstrip()
    return s == "echo" or s.startswith("echo ") or s.startswith("echo\t")


_STEP_BOUNDARY_RE = re.compile(r"^\s*-\s+(name|uses|run|id)\s*:")


def static_flags(yml_text: str, rel_path: str) -> list[dict]:
    """P0/P1/P2 findings that are true of the *file*, each with file:line."""
    flags: list[dict] = []
    lines = _lines(yml_text)

    def hit(pattern, flag, why, regex=True):
        rx = re.compile(pattern) if regex else None
        for i, line in enumerate(lines, 1):
            if _is_comment(line) or _is_echo(line):
                continue
            ok = rx.search(line) if rx else pattern in line
            if ok:
                flags.append({"flag": flag, "why": why, "evidence": f"{rel_path}:{i}"})
                return

    # P0 — credential / TLS handling
    hit(r"ssl:verify-certificate\s+no", "P0",
        "TLS certificate verification disabled on a secret-bearing transfer")
    hit(r"curl[^\n]*(-k\b|--insecure)", "P0", "curl skips certificate validation")
    # --force(?![-\w]) so --force-with-lease (the safer variant) does not match.
    hit(r"git\s+push[^\n]*--force(?![-\w])", "P0", "force-push can destroy other agents' work")

    has_concurrency = re.search(r"^concurrency:", yml_text, re.MULTILINE) is not None
    pushes_main = re.search(r"push:", yml_text) is not None
    writes_repo = re.search(r"safe_push\.sh|git\s+push", yml_text) is not None

    # P1 — reliability
    if pushes_main and writes_repo and not has_concurrency:
        hit(r"push:", "P1", "writes to the repo on push with no concurrency group (rebase race)")
    # Silent-failure shape: a warning followed by exit 0 in the SAME step/run
    # block. The search window resets at each step boundary (`- name:` /
    # `- uses:` / `- run:` / `- id:`), so a warning in one step cannot pair
    # with an `exit 0` belonging to a later step.
    for i, line in enumerate(lines):
        if "::warning::" not in line or _is_comment(line):
            continue
        end = len(lines)
        for j in range(i + 1, len(lines)):
            if _STEP_BOUNDARY_RE.match(lines[j]):
                end = j
                break
        if "exit 0" in "\n".join(lines[i:end]):
            flags.append({"flag": "P1", "why": "warning then exit 0 hides a failed step",
                          "evidence": f"{rel_path}:{i + 1}"})
            break
    if re.search(r"^\s*schedule:", yml_text, re.MULTILINE) and re.search(
            r"^\s*state:\s*disabled", yml_text, re.MULTILINE):
        hit("state:", "P1", "scheduled workflow is disabled", regex=False)

    # P2 — cost / maintenance. Comment lines do not count as a timeout.
    has_timeout = any("timeout-minutes" in line and not _is_comment(line) for line in lines)
    if not has_timeout:
        flags.append({"flag": "P2", "why": "no timeout-minutes (a hang burns the full 6h default)",
                      "evidence": f"{rel_path}:1"})
    return flags


# ------------------------------------------------------------------------ tracker
def load_tracker(db_path: Path) -> dict:
    """path -> {runs, failures, failure_rate, avg_minutes} straight from the run table."""
    if not db_path or not db_path.exists():
        return {}
    p = Path(db_path)
    if not p.is_absolute():
        p = p.absolute()
    con = sqlite3.connect(f"{p.as_uri()}?mode=ro", uri=True)
    try:
        q = """
        select path,
               count(*) n,
               sum(case when conclusion in (%s) then 1 else 0 end) fails,
               avg(duration_s) / 60.0 avg_min
        from runs group by path
        """ % ",".join("?" * len(BAD_CONCLUSIONS))
        out = {}
        for path, n, fails, avg_min in con.execute(q, BAD_CONCLUSIONS):
            out[path] = {
                "runs": n,
                "failures": fails,
                "failure_rate": round(100.0 * (fails or 0) / n, 2) if n else None,
                "avg_minutes": round(avg_min, 2) if avg_min is not None else None,
            }
        return out
    finally:
        con.close()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True, help="corpus repo folder (contains WORKFLOWS/)")
    ap.add_argument("--workflows-dir", default=None,
                    help="path to the target repo's .github/workflows (enables static flags)")
    ap.add_argument("--tracker", default=None, help="gha_job_tracker.sqlite3")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    repo = Path(a.repo_dir)
    wf_dir = Path(a.workflows_dir) if a.workflows_dir else None
    measured = load_tracker(Path(a.tracker)) if a.tracker else {}

    counts = {"event_type": {}, "quadrant": {}, "flags": {}}
    changed = 0

    # Load every meta first. Per-source thresholds are computed over ALL
    # measurements from that source BEFORE any larger-sample pick:
    #   tracker      -> every path in load_tracker() (all measured paths)
    #   usage-export -> every cost.runs in the corpus
    # Computing the threshold over the *picked* subset is degenerate for a
    # source whose picked cohort is mostly sub-floor (tracker: 3 values >= 5
    # picked -> threshold 12, the max; all tracker paths -> 22).
    # Embedded metrics_measured (written by a previous tracker run) are used
    # as tracker measurements for paths the DB does not cover, so a re-run
    # without the gx10-local DB still reproduces the tracker universe from
    # the repo alone. DB values take precedence and are never double-counted.
    metas = []
    for p in sorted((repo / "WORKFLOWS").glob("*/meta.json")):
        metas.append((p, json.loads(p.read_text(encoding="utf-8"))))

    tracker_universe = dict(measured)
    for _p, m in metas:
        rel0 = m.get("path") or ""
        emb = m.get("metrics_measured") or {}
        if rel0 and emb.get("runs") and rel0 not in tracker_universe:
            tracker_universe[rel0] = {
                "runs": emb.get("runs"),
                "failure_rate": emb.get("failure_rate"),
                "avg_minutes": emb.get("avg_minutes"),
            }

    thresholds = {
        "tracker": high_runs_threshold([v.get("runs") for v in tracker_universe.values()]),
        "usage-export": high_runs_threshold(
            [((m.get("cost") or {}).get("runs")) for _p, m in metas]),
        "none": MIN_RUNS,
    }

    # Pass 1: pick the measurement source for every meta (larger sample wins).
    picked = []
    for p, m in metas:
        rel = m.get("path") or ""
        t = tracker_universe.get(rel) or {}
        cost = m.get("cost") or {}
        # Use the LARGER sample, not a fixed source preference: a workflow with 3 runs in the
        # short tracker window but 849 runs in the usage export is well measured, and calling it
        # "sample too small" throws away the only real data about how often it runs.
        # Tie-break: tracker is first in cand, and max() keeps the first maximal
        # element, so equal sample sizes prefer tracker (documented here).
        cand = []
        if t.get("runs"):
            cand.append((t["runs"], t["failure_rate"], t["avg_minutes"], "tracker"))
        if cost.get("runs"):
            cand.append((cost["runs"], cost.get("failure_pct"),
                         cost.get("avg_minutes_per_run"), "usage-export"))
        if cand:
            runs, fr, avg_min, source = max(cand, key=lambda c: c[0])
        else:
            runs = fr = avg_min = None
            source = "none"
        picked.append((p, m, rel, t, runs, fr, avg_min, source))

    for p, m, rel, t, runs, fr, avg_min, source in picked:
        quad, reason = quadrant(fr, runs, thresholds[source])

        # --- flags: only when we have the YAML on this host --------------------
        flags = []
        inert = re.search(r"\.(disabled|retired|draft)$", rel) is not None
        if wf_dir and not inert:
            yml = wf_dir / Path(rel).name
            if yml.exists():
                flags = static_flags(yml.read_text(encoding="utf-8", errors="replace"), rel)
            else:
                # Anchor citations to this repo's own snapshot when the target
                # repo's .github/workflows is not on this host, so file:line
                # verifies in-repo instead of drifting against another tree.
                snapshot = repo / "WORKFLOWS" / p.parent.name / "workflow.yml"
                if snapshot.exists():
                    ev = f"WORKFLOWS/{p.parent.name}/workflow.yml"
                    flags = static_flags(
                        snapshot.read_text(encoding="utf-8", errors="replace"), ev)

        m["event_type"] = event_type(m.get("triggers"))
        m["priority_quadrant"] = quad
        m["priority"] = {
            "quadrant": quad,
            "reason": reason,
            "source": source,
            "runs": runs,
            "failure_rate": fr,
            "avg_minutes": avg_min,
            "flags": sorted({f["flag"] for f in flags}),
            "findings": flags[:40],
        }
        if measured.get(rel):
            m["metrics_measured"] = dict(t, source="gha_job_tracker.sqlite3")

        counts["event_type"][m["event_type"]] = counts["event_type"].get(m["event_type"], 0) + 1
        counts["quadrant"][quad] = counts["quadrant"].get(quad, 0) + 1
        for f in flags:
            counts["flags"][f["flag"]] = counts["flags"].get(f["flag"], 0) + 1

        if not a.dry_run:
            p.write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8")
            changed += 1

    print(f"failure >= {FAIL_HIGH_PCT}% = high; high runs = p{int(HIGH_RUNS_PERCENTILE*100)} "
          f"of measured runs per source, floor {MIN_RUNS}")
    print("run thresholds by source:", dict(sorted(thresholds.items())))
    print(f"measured via tracker for {len(measured)} paths; metas written: {changed}")
    print("event_type:", dict(sorted(counts["event_type"].items(), key=lambda kv: -kv[1])))
    print("quadrant  :", dict(sorted(counts["quadrant"].items())))
    print("flags     :", dict(sorted(counts["flags"].items())))

    if not a.dry_run:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import importlib
        build_index = importlib.import_module("build_index")
        sys.argv = ["build_index", "--repo-dir", str(repo)]
        build_index.main()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
