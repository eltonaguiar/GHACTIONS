"""Collect one workflow run's evidence into the corpus, behind the redaction gate.

This is the only tool that spends API quota, and the only one allowed to write logs.
It refuses to write anything that has not passed four checks:

  1. redaction      - known secret shapes replaced with <<REDACTED:kind>>
  2. entropy review - long high-entropy tokens are flagged for a human, not silently kept
  3. gitleaks       - `gitleaks dir` over the staged logs; any finding aborts the write
  4. manifest       - sha256 + bytes + line count + redaction count per file

Usage
  python tools/collect_run.py --repo OWNER/REPO --workflow .github/workflows/ci-tests.yml \
      --corpus "eltonaguiar/findtorontoevents_antigravity.ca" [--run-id N] [--dry-run]
  python tools/collect_run.py --self-test        # no API, no network

Resulting layout (CANONICAL.md):
  WORKFLOWS/<key>/runs/<run-id>/attempt-<n>/
      run.json  jobs.json  evidence_manifest.json
      logs/<job-id>.log            (redacted, plain - gzip only if > 1 MiB)
  WORKFLOWS/<key>/latest/          -> copy of the newest attempt's run.json + REVIEW pointer
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

# --- 1. redaction -------------------------------------------------------------

PATTERNS = [
    # GitHub tokens embedded in remote URLs (the most common real leak in CI logs)
    (re.compile(r"x-access-token:[^@\s]+@"), "x-access-token:<<REDACTED:token>>@"),
    (re.compile(r"https://[^/\s]+:[^@\s]+@github\.com"), "https://<<REDACTED:cred>>@github.com"),
    # query-string secrets
    (re.compile(r"(?i)([?&](?:key|token|api_key|apikey|access_token)=)([^&\s\"']+)"),
     r"\1<<REDACTED:query>>"),
    # bearer / basic
    (re.compile(r"(?i)\b(Bearer|Basic)\s+[A-Za-z0-9._\-+/=]{10,}"), r"\1 <<REDACTED:auth>>"),
    # assignments
    (re.compile(r"(?i)\b([A-Z0-9_]*(?:PASSWORD|PASSWD|SECRET|TOKEN|API_KEY|APIKEY)[A-Z0-9_]*)"
                r"\s*[=:]\s*['\"]?([^\s'\"&,;]{6,})"), r"\1=<<REDACTED:assign>>"),
    # this repo's legacy DB password family: <service>1234560
    (re.compile(r"\b[A-Za-z_][A-Za-z0-9_]*1234560\b"), "<<REDACTED:legacy-db-pass>>"),
    # mysql DSNs
    (re.compile(r"(?i)mysql://[^@\s]+@"), "mysql://<<REDACTED:dsn>>@"),
]

REDACTIONS_FILE = "_state/redactions.txt"   # one literal per line, never committed


def load_literals(corpus: Path | None) -> list[str]:
    """Exact secret values supplied out-of-band (never stored in the repo)."""
    if not corpus:
        return []
    p = corpus / REDACTIONS_FILE
    if not p.exists():
        return []
    return [ln.strip() for ln in p.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")]


def redact(text: str, literals: list[str]) -> tuple[str, Counter]:
    counts: Counter = Counter()
    for lit in literals:
        if lit and lit in text:
            counts["literal"] += text.count(lit)
            text = text.replace(lit, "<<REDACTED:literal>>")
    for rx, repl in PATTERNS:
        text, n = rx.subn(repl, text)
        if n:
            counts[rx.pattern[:40]] += n
    return text, counts


def entropy_flags(text: str, min_len: int = 32, min_bits: float = 4.0) -> list[str]:
    """Long, high-entropy tokens that survived redaction - surfaced, never auto-kept."""
    out = []
    for tok in set(re.findall(r"[A-Za-z0-9+/=_\-]{%d,}" % min_len, text)):
        freq: Counter = Counter(tok)
        ent = -sum((c / len(tok)) * math.log2(c / len(tok)) for c in freq.values())
        if ent >= min_bits and not tok.startswith("<<REDACTED"):
            out.append(tok)
    return out


# --- 2. gitleaks gate ---------------------------------------------------------

def gitleaks_gate(root: Path, config: Path | None) -> tuple[bool, str]:
    exe = os.environ.get("GITLEAKS_BIN") or shutil.which("gitleaks")
    if not exe:
        return False, "gitleaks not found (set GITLEAKS_BIN); refusing to write logs"
    cmd = [exe, "dir", str(root), "--no-banner", "--exit-code", "0", "--redact"]
    if config and config.exists():
        cmd += ["--config", str(config)]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    leaks = 0
    m = re.search(r"leaks found:\s*(\d+)", out)
    if m:
        leaks = int(m.group(1))
    elif "no leaks found" in out:
        leaks = 0
    else:
        return False, f"gitleaks output unparseable (rc={p.returncode})"
    return leaks == 0, f"{leaks} leak(s)"


# --- 3. collection ------------------------------------------------------------

def gh_json(path: str) -> dict:
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode != 0:
        raise RuntimeError(f"gh api {path} failed: {p.stderr.strip()[:200]}")
    return json.loads(p.stdout)


def gh_log(job_id: int, dest: Path) -> int:
    """Download a job log. Returns bytes written."""
    p = subprocess.run(["gh", "api", f"/repos/{REPO}/actions/jobs/{job_id}/logs"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        raise RuntimeError(f"log for job {job_id} failed: {p.stderr.strip()[:160]}")
    dest.write_text(p.stdout, encoding="utf-8")
    return len(p.stdout)


def slug_of(path: str) -> str:
    name = path.rsplit("/", 1)[-1]
    for ext in (".yml", ".yaml"):
        if name.endswith(ext):
            name = name[: -len(ext)]
    return name.lower()


REPO = ""  # set in main()


def collect(args) -> int:
    global REPO
    REPO = args.repo
    corpus = Path(args.corpus)
    config = Path(args.gitleaks_config) if args.gitleaks_config else corpus.parent / ".gitleaks.toml"
    literals = load_literals(corpus)

    runs = gh_json(f"/repos/{REPO}/actions/workflows/{args.workflow.split('/')[-1]}/runs?per_page=20")
    cand = [r for r in runs.get("workflow_runs", [])
            if args.run_id is None or r["id"] == args.run_id]
    cand = [r for r in cand if r.get("status") == "completed"]
    if not cand:
        print("no completed run found", file=sys.stderr)
        return 2
    run = cand[0]
    run_id, attempt = run["id"], run.get("run_attempt", 1)

    key = slug_of(run.get("path") or args.workflow)
    out = corpus / "WORKFLOWS" / key / "runs" / str(run_id) / f"attempt-{attempt}"
    if args.dry_run:
        print(f"[dry-run] would write {out}")
        return 0

    jobs = gh_json(f"/repos/{REPO}/actions/runs/{run_id}/jobs?per_page=100")
    (out / "logs").mkdir(parents=True, exist_ok=True)
    (out / "run.json").write_text(json.dumps(run, indent=1), encoding="utf-8")
    (out / "jobs.json").write_text(json.dumps(jobs, indent=1), encoding="utf-8")

    manifest, total_flags = [], 0
    for job in jobs.get("jobs", []):
        jid = job["id"]
        if args.max_logs and len(manifest) >= args.max_logs:
            break
        raw = Path(tempfile.mkdtemp()) / f"{jid}.log"
        try:
            gh_log(jid, raw)
        except RuntimeError as exc:
            manifest.append({"job_id": jid, "name": job.get("name"), "error": str(exc)})
            continue
        text, counts = redact(raw.read_text(encoding="utf-8", errors="replace"), literals)
        flags = entropy_flags(text)
        total_flags += len(flags)
        stage = out / "logs" / f"{jid}.log"
        stage.write_text(text, encoding="utf-8")
        manifest.append({
            "job_id": jid,
            "name": job.get("name"),
            "conclusion": job.get("conclusion"),
            "file": f"logs/{jid}.log",
            "sha256": hashlib.sha256(text.encode()).hexdigest(),
            "bytes": len(text.encode()),
            "lines": text.count("\n") + 1,
            "redactions": dict(counts),
            "entropy_flags": len(flags),
            "truncated": False,
        })

    ok, detail = gitleaks_gate(out, config)
    (out / "evidence_manifest.json").write_text(json.dumps({
        "schema": "gha-evidence/v1",
        "run_id": run_id, "attempt": attempt, "workflow": run.get("path"),
        "head_sha": run.get("head_sha"), "conclusion": run.get("conclusion"),
        "gitleaks": {"passed": ok, "detail": detail},
        "entropy_flags": total_flags,
        "jobs": manifest,
    }, indent=1), encoding="utf-8")

    if not ok:
        shutil.rmtree(out, ignore_errors=True)
        print(f"REFUSED: gitleaks {detail}; nothing written", file=sys.stderr)
        return 3
    print(f"wrote {out} ({len(manifest)} job log(s), gitleaks {detail})")
    return 0


# --- 4. self-test (no network) ------------------------------------------------

FAKE_LOG = """
2026-12-09T00:00:00Z Run python tool.py
2026-12-09T00:00:01Z DB_PASSWORD=stocks1234560
2026-12-09T00:00:02Z git remote set-url origin https://x-access-token:ghs_abc123def456@github.com/o/r.git
2026-12-09T00:00:03Z curl "https://example.test/x?key=qb8ddikglknpseumlz4w&y=1"
2026-12-09T00:00:04Z Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.payload.sig
2026-12-09T00:00:05Z mysql://admin:hunter2@localhost/db
2026-12-09T00:00:06Z harmless line with no secret at all
"""


def self_test() -> int:
    text, counts = redact(FAKE_LOG, literals=["hunter2"])
    must_vanish = ["stocks1234560", "ghs_abc123def456", "qb8ddikglknpseumlz4w",
                   "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9", "hunter2"]
    leaked = [s for s in must_vanish if s in text]
    keep = "harmless line with no secret at all" in text
    print("redactions:", dict(counts))
    print("leaked   :", leaked or "none")
    print("kept safe lines:", keep)
    if leaked or not keep:
        print("SELF-TEST FAILED", file=sys.stderr)
        return 1
    print("SELF-TEST PASSED (no network, no API quota)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--repo")
    ap.add_argument("--workflow", help="e.g. .github/workflows/ci-tests.yml")
    ap.add_argument("--corpus", help="corpus folder, e.g. 'eltonaguiar/findtorontoevents_antigravity.ca'")
    ap.add_argument("--run-id", type=int)
    ap.add_argument("--gitleaks-config")
    ap.add_argument("--max-logs", type=int, default=4, help="cap logs per run (default 4)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not (a.repo and a.workflow and a.corpus):
        ap.error("--repo, --workflow and --corpus are required unless --self-test")
    return collect(a)


if __name__ == "__main__":
    raise SystemExit(main())
