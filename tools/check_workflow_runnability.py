#!/usr/bin/env python3
"""Assert that every workflow snapshot in the corpus could actually start, and show the runs that never did.

Why this exists
---------------
On 2026-12-09 two runs of `money-ready-registry-gate` - a *blocking* financial gate - concluded `failure` with **zero
jobs**. GitHub could not start the workflow because the file at those commits carried nested merge-conflict markers:

    43| <<<<<<< HEAD
    44| <<<<<<< HEAD
    45| =======
    46| >>>>>>> origin/main
    47|         uses: actions/checkout@v7
    ...
    53|         uses: actions/checkout@v6

`gh run view --log-failed` returned **no lines at all** - a run with no jobs has no job logs - so log-based review cannot
see this class. Two blocking gate runs vanished, and the only trace was a red badge with nothing behind it.

The corpus stores a copy of every workflow (`WORKFLOWS/<slug>/latest/workflow.yml`) and the job JSON of every collected
run (`runs/<slug>/jobs_<id>.json`). Both facts are checkable here, without the network:

* a stored snapshot that does not parse as YAML could not have started either;
* a stored run with an empty `jobs` list is a run that never started.

The snapshot check is fatal. The zero-job count is reported and named, because a stored run is history - the snapshot may
have been repaired since, which is exactly what the corpus should be able to say.
"""
import argparse, json, os, re, sys

try:
    import yaml
except ImportError:                                    # the corpus runs this in CI where PyYAML is present
    yaml = None

CORPUS = os.path.join("eltonaguiar", "findtorontoevents_antigravity.ca")


def snapshots(root):
    base = os.path.join(root, CORPUS, "WORKFLOWS")
    for slug in sorted(os.listdir(base)):
        p = os.path.join(base, slug, "latest", "workflow.yml")
        if os.path.exists(p):
            yield slug, p


def zero_job_runs(root):
    """Every stored run JSON whose jobs list is empty - a run GitHub created and then could not populate."""
    base = os.path.join(root, CORPUS, "runs")
    if not os.path.isdir(base):
        return []
    out = []
    for slug in sorted(os.listdir(base)):
        d = os.path.join(base, slug)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not (fn.startswith("jobs_") and fn.endswith(".json")):
                continue
            try:
                with open(os.path.join(d, fn), encoding="utf-8") as fh:
                    obj = json.load(fh)
            except (OSError, ValueError):
                continue
            jobs = obj.get("jobs") if isinstance(obj, dict) else obj
            if isinstance(jobs, list) and not jobs:
                rid = re.sub(r"\D", "", fn)
                out.append((slug, rid))
    return out


def check(root):
    bad, scanned = [], 0
    if yaml is None:
        print("::error::PyYAML is required to parse workflow snapshots")
        return 1
    for slug, path in snapshots(root):
        scanned += 1
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                yaml.safe_load(fh)
        except yaml.YAMLError as exc:
            mark = getattr(exc, "problem_mark", None)
            where = f" line {mark.line + 1}" if mark is not None else ""
            bad.append((slug, f"{str(exc).splitlines()[0]}{where}"))
    zero = zero_job_runs(root)
    print(f"workflow snapshots parsed: {scanned} | unparseable: {len(bad)}")
    for slug, err in bad:
        print(f"::error::{slug}: stored workflow.yml does not parse ({err}) - a snapshot that cannot parse could not have started")
    print(f"stored runs with zero jobs: {len(zero)}")
    for slug, rid in zero[:20]:
        print(f"   ZERO-JOB {slug} run {rid} - GitHub created the run and populated no jobs; the file was invalid at that commit")
    if len(zero) > 20:
        print(f"   ... {len(zero) - 20} more")
    return 1 if bad else 0


def _self_test():
    import shutil, tempfile
    if yaml is None:
        print("::error::self-test needs PyYAML")
        return 1
    root = tempfile.mkdtemp()
    try:
        wf = os.path.join(root, CORPUS, "WORKFLOWS")
        good = os.path.join(wf, "good", "latest"); bad = os.path.join(wf, "bad", "latest")
        runs = os.path.join(root, CORPUS, "runs", "good")
        for d in (good, bad, runs):
            os.makedirs(d)
        open(os.path.join(good, "workflow.yml"), "w").write("name: g\non: push\njobs:\n  a:\n    runs-on: ubuntu-latest\n")
        open(os.path.join(bad, "workflow.yml"), "w").write("name: b\njobs:\n  a:\n<<<<<<< HEAD\n=======\n>>>>>>> x\n")
        json.dump({"jobs": []}, open(os.path.join(runs, "jobs_48425268119.json"), "w"))
        if check(root) == 0:
            print("::error::self-test: a snapshot with conflict markers was accepted")
            return 1
        # repair the bad snapshot; now only the zero-job report remains, which is not fatal
        open(os.path.join(bad, "workflow.yml"), "w").write("name: b\njobs:\n  a:\n    runs-on: ubuntu-latest\n")
        if check(root) != 0:
            print("::error::self-test: a corpus of parseable snapshots failed --check")
            return 1
        print("self-test OK: conflict markers in a snapshot are fatal; zero-job runs are reported without failing a healthy corpus")
        return 0
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description="stored workflow snapshots must parse; zero-job runs are named")
    ap.add_argument("--root", default=".")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    return _self_test() if a.self_test else check(a.root)


if __name__ == "__main__":
    sys.exit(main())
