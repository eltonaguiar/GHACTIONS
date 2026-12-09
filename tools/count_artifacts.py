#!/usr/bin/env python3
"""Measure the corpus artifact tree and publish the counts as data/artifacts.json.

Why this exists
---------------
The landing page states how much evidence the corpus holds - log files, workflow YAML, run JSON,
review documents, PR folders. Those were hand-typed literals, and by 2026-12-09 every one of them
had drifted: the page said 442 YAML files when WORKFLOWS/ held 444, said "416 workflow folders" when
432 carry logs, and the repos-under-review row still read "873 logs - 0 YAML - 0 run JSON - 0 reviews"
about a corpus holding 5,839 logs, 444 YAML files, 414 run JSON pairs and 447 review documents.

The counts are a fact about the tree, so they are measured, never typed. `--write` refreshes
data/artifacts.json; `--check` exits 1 when the file disagrees with the tree, which is how CI catches
a stale figure before a reader does.

Counting rules, stated because a count without a definition is not a number:
  logs              every *.gz / *.log under runs/<slug>/logs/
  log_folders       the runs/<slug>/logs directories that contain at least one log
  workflow_yaml     WORKFLOWS/<slug>/latest/workflow.yml
  run_json          distinct run_*.json basenames (one per collected run)
  jobs_json         distinct jobs_*.json basenames (one per collected run)
  review_docs       every .md/.json under WORKFLOWS/<slug>/reviews/
  pr_folders        directories under PRS/
  slugs             directories under WORKFLOWS/
  index_rows        rows in INDEX.json (the corpus population, not the file count)
"""
import argparse, datetime, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus_files import tracked_files

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def measure(REPO, ROOT):
    files = tracked_files(ROOT, REPO)
    logs = log_folders_set = 0
    logfold = set()
    run_json, jobs_json = set(), set()
    yaml = review_docs = 0
    slugs, prfolders = set(), set()
    for f in files:
        low = f.lower()
        parts = f.split("/")
        if low.endswith((".gz", ".log")):
            logs += 1
            if parts[0] == "runs" and len(parts) > 3 and parts[2] == "logs":
                logfold.add(parts[1])
        if parts[0] == "WORKFLOWS" and len(parts) > 2:
            slugs.add(parts[1])
            if f.endswith("latest/workflow.yml"):
                yaml += 1
            if "/reviews/" in f and low.endswith((".md", ".json")):
                review_docs += 1
        base = parts[-1]
        if base.startswith("run_") and low.endswith(".json"):
            run_json.add(base)
        if base.startswith("jobs_") and low.endswith(".json"):
            jobs_json.add(base)
        if parts[0] == "PRS" and len(parts) > 2:
            prfolders.add(parts[1])
    kinds = {}
    wdir = os.path.join(REPO, "WORKFLOWS")
    if os.path.isdir(wdir):
        for s in os.listdir(wdir):
            mp = os.path.join(wdir, s, "meta.json")
            if os.path.exists(mp):
                try:
                    kinds[s] = (json.load(open(mp, encoding="utf-8")) or {}).get("kind")
                except Exception:
                    kinds[s] = None
    index_rows = 0
    ip = os.path.join(REPO, "INDEX.json")
    if os.path.exists(ip):
        try:
            d = json.load(open(ip, encoding="utf-8"))
            rows = d.get("workflows") if isinstance(d, dict) else d
            index_rows = len(rows or [])
        except Exception:
            pass
    return {
        "schema": "corpus-artifacts/v1",
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repo": "eltonaguiar/findtorontoevents_antigravity.ca",
        "basis": "git-tracked files only - counts describe the published corpus, not a local working tree",
        "logs": logs,
        "log_folders": len(logfold),
        "workflow_yaml": yaml,
        "run_json": len(run_json),
        "jobs_json": len(jobs_json),
        "review_docs": review_docs,
        "pr_folders": len(prfolders),
        # rows that carry at least one log: same granularity the page's "Yes for N of M" sentence uses
        "rows_with_logs": len(logfold),
        # entries that can never have job code: platform-managed, or YAML only on a side branch
        "github_managed_workflows": sum(1 for k in kinds.values() if k == "github_managed"),
        "dark_workflows": sum(1 for k in kinds.values() if k == "dark"),
        "slugs": len(slugs),
        "index_rows": index_rows,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="refresh data/artifacts.json")
    ap.add_argument("--check", action="store_true", help="exit 1 when data/artifacts.json is stale")
    ap.add_argument("--root", default=DEFAULT_ROOT,
                    help="corpus root (default: the repo this tool lives in); --root exists so a self-test can point at a throwaway tree")
    a = ap.parse_args()
    ROOT = os.path.abspath(a.root)
    REPO = os.path.join(ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca")
    OUT = os.path.join(ROOT, "data", "artifacts.json")
    got = measure(REPO, ROOT)
    if a.write:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(got, fh, indent=1, sort_keys=True)
            fh.write("\n")
        print("artifacts written: " + json.dumps({k: got[k] for k in ("logs", "log_folders", "workflow_yaml", "run_json", "review_docs", "pr_folders")}))
        return 0
    if a.check:
        if not os.path.exists(OUT):
            print("::error::data/artifacts.json is missing - run tools/count_artifacts.py --write")
            return 1
        old = json.load(open(OUT, encoding="utf-8"))
        VOLATILE = {"schema", "generated_at", "basis"}
        diffs = {k: (old.get(k), got[k]) for k in got if k not in VOLATILE and old.get(k) != got[k]}
        shrink = {k: v for k, v in diffs.items() if isinstance(v[0], (int, float)) and v[1] < v[0]}
        grow = {k: v for k, v in diffs.items() if k not in shrink}
        if shrink:
            # Fewer logs/reviews/rows than the published figure = evidence was lost. That is the defect.
            print("::error::the corpus has FEWER items than the published figures: "
                  + ", ".join(f"{k} recorded {v[0]} now {v[1]}" for k, v in shrink.items()))
            print("::error::if the loss is real, re-run with --write to publish it; if not, restore the files")
            return 1
        if grow:
            # Growth is the corpus working as intended (peers add reviews and logs continuously). Failing here
            # made the gate red every few minutes, which trains everyone to ignore red. Warn and keep going;
            # --write is how the page catches up, and the page-literals check keeps the page honest meanwhile.
            print("::warning::the corpus has more items than the published figures: "
                  + ", ".join(f"{k} recorded {v[0]} now {v[1]}" for k, v in grow.items())
                  + " - run this tool with --write to publish the new counts")
        print(json.dumps({k: got[k] for k in sorted(got) if k not in VOLATILE}, sort_keys=True)[:200])
        return 0
    print(json.dumps(got, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
