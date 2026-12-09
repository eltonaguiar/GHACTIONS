#!/usr/bin/env python3
"""Evidence bundle for one scheduled workflow: run times vs the job's own timeout-minutes.

Why this exists
---------------
"We reviewed it" is not evidence. For a scheduled workflow the three numbers that decide whether a
green run means anything are: how long it actually took, what the job's own `timeout-minutes` allows,
and whether any recent run ended `cancelled` (a cancelled run is a skip with extra steps).

Usage
-----
    python tools/sched_evidence.py --slugs genome-evolution peer-claim-verification --repo owner/name
    python tools/sched_evidence.py --all-active --repo owner/name --limit 40 --out reports/sched_evidence.json
    python tools/sched_evidence.py --slugs foo --offline      # parses YAML only, no API calls

Offline mode still reports cron, timeout-minutes, continue-on-error count and `exit 1` count, so it is
useful in CI where the token has no actions:read.

Exit codes: 0 ok, 2 usage/parse error, 3 GitHub API unavailable (quota/403) - the caller should retry,
not treat it as "no findings".
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys

GH = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"


def run_gh(args, timeout=120):
    try:
        p = subprocess.run([GH] + args, capture_output=True, text=True, timeout=timeout)
    except Exception as exc:                     # noqa: BLE001
        return None, str(exc)
    if p.returncode != 0:
        return None, (p.stderr or p.stdout).strip()[:400]
    return p.stdout, None


def minutes(a, b):
    try:
        x = dt.datetime.strptime(a, "%Y-%m-%dT%H:%M:%SZ")
        y = dt.datetime.strptime(b, "%Y-%m-%dT%H:%M:%SZ")
        return round((y - x).total_seconds() / 60, 1)
    except Exception:                            # noqa: BLE001
        return None


def parse_yaml_bits(path):
    """Static facts that need no API: crons, timeout, masking shape."""
    text = open(path, encoding="utf-8", errors="replace").read()
    crons = re.findall(r"^\s*-\s*cron:\s*['\"]?([^'\"\n#]+)", text, re.M)
    # a commented-out cron must not be counted as active
    active = []
    for line in text.splitlines():
        m = re.match(r"^\s*-\s*cron:\s*['\"]?([^'\"\n#]+)", line)
        if m:
            active.append(m.group(1).strip())
    timeouts = [int(x) for x in re.findall(r"timeout-minutes:\s*(\d+)", text)]
    return {
        "crons": active,
        "crons_commented": len(crons) - len(active),
        "timeout_minutes": timeouts,
        "continue_on_error": text.count("continue-on-error"),
        "exit_nonzero": len(re.findall(r"\bexit 1\b", text)),
        "has_schedule": bool(re.search(r"^\s*schedule:", text, re.M)),
    }


def evidence_for(slug, repo, per_page=10):
    out = {"slug": slug}
    path = os.path.join(os.path.dirname(__file__), "..", "WORKFLOWS", slug, "workflow.yml")
    path = os.path.abspath(path)
    if not os.path.exists(path):
        out["error"] = "workflow.yml not in corpus"
        return out
    out.update(parse_yaml_bits(path))
    out["file"] = slug + ".yml"

    raw, err = run_gh(["api", f"repos/{repo}/actions/workflows/{slug}.yml/runs?event=schedule&per_page={per_page}"])
    if raw is None:
        out["api_error"] = err
        return out
    try:
        runs = json.loads(raw).get("workflow_runs", [])
    except Exception as exc:                     # noqa: BLE001
        out["api_error"] = f"unparseable response: {exc}"
        return out

    durs, rows = [], []
    for r in runs:
        d = minutes(r.get("run_started_at"), r.get("updated_at"))
        rows.append({"id": r.get("id"), "conclusion": r.get("conclusion"), "created_at": r.get("created_at"),
                     "minutes": d})
        if d is not None:
            durs.append(d)
    tmo = out["timeout_minutes"][0] if out["timeout_minutes"] else None
    out["runs"] = rows
    out["last_conclusion"] = rows[0]["conclusion"] if rows else None
    out["last_id"] = rows[0]["id"] if rows else None
    out["n_sched"] = len(rows)
    out["n_failure"] = sum(1 for r in rows if r["conclusion"] == "failure")
    out["n_cancelled"] = sum(1 for r in rows if r["conclusion"] == "cancelled")
    out["max_minutes"] = max(durs) if durs else None
    out["median_minutes"] = sorted(durs)[len(durs) // 2] if durs else None

    if tmo and out["max_minutes"] is not None:
        ratio = out["max_minutes"] / tmo
        out["timeout_ratio"] = round(ratio, 2)
        if ratio > 1:
            out["flag"] = "OVER_TIMEOUT"
        elif ratio > 0.8:
            out["flag"] = "AT_LIMIT"
        else:
            out["flag"] = "WITHIN_BUDGET"
    else:
        out["timeout_ratio"] = None
        out["flag"] = "UNKNOWN"
    return out


def corpus_slugs(root):
    out = []
    for meta in glob.glob(os.path.join(root, "WORKFLOWS", "*", "meta.json")):
        m = json.load(open(meta, encoding="utf-8"))
        if m.get("workflow_state") == "active" and "schedule" in (m.get("triggers") or []):
            out.append(m["slug"])
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=os.environ.get("GHA_REPO", "eltonaguiar/findtorontoevents_antigravity.ca"))
    ap.add_argument("--slugs", nargs="*", default=[])
    ap.add_argument("--all-active", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    slugs = args.slugs or (corpus_slugs(root) if args.all_active else [])
    if not slugs:
        ap.error("give --slugs or --all-active")
    if args.limit:
        slugs = slugs[:args.limit]

    results, api_dead = [], False
    for s in slugs:
        if args.offline:
            path = os.path.join(root, "WORKFLOWS", s, "workflow.yml")
            r = {"slug": s}
            r.update(parse_yaml_bits(path) if os.path.exists(path) else {"error": "missing"})
        else:
            r = evidence_for(s, args.repo)
            if r.get("api_error"):
                api_dead = True
        results.append(r)
        flag = r.get("flag", "-")
        print(f"{s[:34]:34s} sched={r.get('n_sched','-'):>3} fail={r.get('n_failure','-'):>2} "
              f"cancel={r.get('n_cancelled','-'):>2} tmo={r.get('timeout_minutes')} "
              f"max={r.get('max_minutes')} {flag}")

    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        json.dump(results, open(args.out, "w", encoding="utf-8"), indent=1)
        print("wrote", args.out, os.path.getsize(args.out), "B")
    if api_dead:
        print("WARNING: at least one API call failed (quota/403) - results are partial", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
