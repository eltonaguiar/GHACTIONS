#!/usr/bin/env python3
"""Collect GitHub Actions runs by TIME WINDOW, not by walking workflows one at a time.

Why this exists
---------------
The corpus collector walks workflow -> latest runs. That is blind to an event which
touches many workflows at once and is expensive to discover the same way: a burst seen
on 2026-12-09 (355 workflows failing between 10:44 and 10:48) costs ~355 per-workflow
queries to find, and NONE if the walk happens before the burst. One `created=<range>`
query returns every workflow's runs together -- the same burst characterised completely
in 6 paginated calls.

It also classifies a run that never started. A run whose `run_started_at` equals
`created_at` and whose conclusion is `failure` had NO job created -- that is evidence
about the service, not about the workflow, and must never move a verdict to RED.

Usage
-----
  python tools/fetch_run_window.py --repo owner/name \
      --created 2026-12-09T10:40:00Z..2026-12-09T11:00:00Z \
      --out _state/run-windows/2026-12-09T1040.json

Quota: one page = 100 runs. A 512-run window is 6 calls.
"""
import argparse, json, os, subprocess, sys

PAGE = 100
MAX_PAGES = 30


def _gh_json(args):
    r = subprocess.run(["gh"] + args, capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout or "").strip()[:300])
    return json.loads(r.stdout)


def fetch(runs_fn, repo, created, max_pages=MAX_PAGES):
    """Page through /actions/runs for a created-range. runs_fn(endpoint) -> dict."""
    out = []
    for page in range(1, max_pages + 1):
        ep = (f"repos/{repo}/actions/runs?created={created}"
              f"&per_page={PAGE}&page={page}")
        d = runs_fn(ep)
        chunk = d.get("workflow_runs", []) or []
        out.extend(chunk)
        if len(chunk) < PAGE:
            break
    return out


def classify(run):
    """RUN_NOT_STARTED vs FAILED vs other.

    A run that never created a job has run_started_at == created_at. GitHub still records
    conclusion=failure for it. That is a service-level rejection, not a workflow defect.
    """
    concl = run.get("conclusion")
    if concl != "failure":
        return concl or "pending"
    if run.get("run_started_at") and run.get("created_at") \
            and run["run_started_at"] == run["created_at"]:
        return "RUN_NOT_STARTED"
    return "FAILED"


def summarise(runs):
    by_wf = {}
    for r in runs:
        wf = r.get("path") or r.get("name") or "?"
        rec = by_wf.setdefault(wf, {"name": r.get("name"), "runs": 0,
                                    "failure": 0, "RUN_NOT_STARTED": 0,
                                    "success": 0, "cancelled": 0, "other": 0,
                                    "first": None, "last": None, "shas": []})
        rec["runs"] += 1
        k = classify(r)
        if k in ("RUN_NOT_STARTED", "FAILED"):
            rec["RUN_NOT_STARTED" if k == "RUN_NOT_STARTED" else "failure"] += 1
        elif k in ("success", "cancelled"):
            rec[k] += 1
        else:
            rec["other"] += 1
        at = r.get("created_at")
        if at:
            rec["first"] = min(rec["first"] or at, at)
            rec["last"] = max(rec["last"] or at, at)
        sha = (r.get("head_sha") or "")[:8]
        if sha and sha not in rec["shas"]:
            rec["shas"].append(sha)
    return by_wf


def _self_test():
    """A gate that cannot fail is not a gate: the zero-job classifier must separate."""
    assert classify({"conclusion": "failure", "created_at": "A", "run_started_at": "A"}) == "RUN_NOT_STARTED"
    assert classify({"conclusion": "failure", "created_at": "A", "run_started_at": "B"}) == "FAILED"
    assert classify({"conclusion": "success", "created_at": "A", "run_started_at": "A"}) == "success"
    assert classify({"conclusion": None}) == "pending"
    # pagination: a short page stops the walk; a full page continues
    calls = []
    def fake(ep):
        calls.append(ep)
        n = int(ep.rsplit("page=", 1)[1])
        return {"workflow_runs": [{"path": "a.yml", "conclusion": "success",
                                   "created_at": "T", "run_started_at": "T"}] * (PAGE if n == 1 else 3)}
    runs = fetch(fake, "o/r", "R", max_pages=5)
    assert len(runs) == PAGE + 3, len(runs)
    assert len(calls) == 2, calls
    s = summarise([
        {"path": "a.yml", "conclusion": "failure", "created_at": "T1", "run_started_at": "T1"},
        {"path": "a.yml", "conclusion": "failure", "created_at": "T2", "run_started_at": "T2"},
        {"path": "b.yml", "conclusion": "failure", "created_at": "T3", "run_started_at": "T0"},
        {"path": "b.yml", "conclusion": "success", "created_at": "T4", "run_started_at": "T4"},
    ])
    assert s["a.yml"]["RUN_NOT_STARTED"] == 2, s["a.yml"]
    assert s["b.yml"]["failure"] == 1 and s["b.yml"]["RUN_NOT_STARTED"] == 0, s["b.yml"]
    print("self-test: zero-job run classified RUN_NOT_STARTED, real failure kept FAILED, pagination stops on a short page -- OK")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=False, default="eltonaguiar/findtorontoevents_antigravity.ca")
    ap.add_argument("--created", help="ISO range, e.g. 2026-12-09T10:40:00Z..2026-12-09T11:00:00Z")
    ap.add_argument("--out")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    if not a.created:
        ap.error("--created is required (or use --self-test)")
    def runs_fn(ep):
        return _gh_json(["api", ep])
    runs = fetch(runs_fn, a.repo, a.created)
    by = summarise(runs)
    total_ns = sum(v["RUN_NOT_STARTED"] for v in by.values())
    total_f = sum(v["failure"] for v in by.values())
    print(f"window {a.created}: {len(runs)} runs across {len(by)} workflow files")
    print(f"  RUN_NOT_STARTED (zero-job): {total_ns} | real failures: {total_f}")
    worst = sorted(by.items(), key=lambda kv: -(kv[1]["RUN_NOT_STARTED"] + kv[1]["failure"]))[:15]
    for wf, v in worst:
        if not (v["RUN_NOT_STARTED"] or v["failure"]):
            continue
        print(f"  {v['RUN_NOT_STARTED']:>3} zero-job  {v['failure']:>3} failed  {wf[:78]}")
    if total_ns:
        print("\nRUN_NOT_STARTED is service evidence, not a workflow defect. Do NOT set RED from it.")
    if a.out:
        os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
        json.dump({"window": a.created, "runs": len(runs), "by_workflow": by},
                  open(a.out, "w", encoding="utf-8"), indent=1)
        print(f"\nwrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
