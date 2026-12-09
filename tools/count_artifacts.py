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
import argparse, json, os, sys

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def measure(REPO):
    runs = os.path.join(REPO, "runs")
    wf = os.path.join(REPO, "WORKFLOWS")
    logs = 0
    log_folders = 0
    run_json, jobs_json = set(), set()
    for dp, _, fs in os.walk(REPO):
        for f in fs:
            low = f.lower()
            if low.endswith((".gz", ".log")):
                logs += 1
            elif f.startswith("run_") and low.endswith(".json"):
                run_json.add(f)
            elif f.startswith("jobs_") and low.endswith(".json"):
                jobs_json.add(f)
    if os.path.isdir(runs):
        for slug in os.listdir(runs):
            d = os.path.join(runs, slug, "logs")
            if os.path.isdir(d) and any(f.lower().endswith((".gz", ".log")) for f in os.listdir(d)):
                log_folders += 1
    yaml = review_docs = slugs = 0
    if os.path.isdir(wf):
        for slug in os.listdir(wf):
            d = os.path.join(wf, slug)
            if not os.path.isdir(d):
                continue
            slugs += 1
            if os.path.exists(os.path.join(d, "latest", "workflow.yml")):
                yaml += 1
            rd = os.path.join(d, "reviews")
            if os.path.isdir(rd):
                for dp, _, fs in os.walk(rd):
                    review_docs += len([f for f in fs if f.lower().endswith((".md", ".json"))])
    prs = os.path.join(REPO, "PRS")
    pr_folders = len([x for x in os.listdir(prs) if os.path.isdir(os.path.join(prs, x))]) if os.path.isdir(prs) else 0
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
        "repo": "eltonaguiar/findtorontoevents_antigravity.ca",
        "logs": logs,
        "log_folders": log_folders,
        "workflow_yaml": yaml,
        "run_json": len(run_json),
        "jobs_json": len(jobs_json),
        "review_docs": review_docs,
        "pr_folders": pr_folders,
        "slugs": slugs,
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
    got = measure(REPO)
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
        diff = {k: (old.get(k), got[k]) for k in got if k != "schema" and old.get(k) != got[k]}
        if diff:
            print("::error::data/artifacts.json is stale: " + ", ".join(f"{k} recorded {v[0]} measured {v[1]}" for k, v in diff.items()))
            print("::error::run: python3 tools/count_artifacts.py --write")
            return 1
        print("artifacts: " + json.dumps({k: got[k] for k in ("logs", "log_folders", "workflow_yaml", "run_json", "review_docs", "pr_folders")}) + " - data/artifacts.json agrees with the tree")
        return 0
    print(json.dumps(got, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
