#!/usr/bin/env python3
"""Collect the last-change time of every workflow file on a git ref, incrementally.

Why: a corpus verdict is only as good as the code it was formed on. Four times on 2026-12-10 a
row's verdict described a file that had already been fixed on main (fred_macro.py, rapid-validation
env indentation, strategy-performance-no-regression, quant-auditor-fast-pr). The fix existed and the
reviewer could not see it because nothing recorded WHEN the file last changed.

This tool is deliberately chunked: `git log -1 -- <path>` costs ~0.6 s on this repo's 380k commits,
so 422 files is ~250 s - past a single tool cell. It caches after every file and stops at
--budget-seconds, so re-running resumes instead of restarting.

Usage:
  python tools/collect_workflow_mtimes.py --repo C:/Users/zerou/findtorontoevents_repo \
      --ref origin/main --budget-seconds 110
"""
import argparse, json, os, subprocess, sys, time

GIT = os.environ.get("GIT_BIN", "git")
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUT = os.path.join(HERE, "eltonaguiar", "findtorontoevents_antigravity.ca",
                           "_state", "workflow-mtimes-origin-main.json")


def git(repo, *args):
    return subprocess.run([GIT, "-C", repo] + list(args), capture_output=True, text=True,
                          errors="replace", timeout=120)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--budget-seconds", type=float, default=110.0)
    ap.add_argument("--allow-shallow", action="store_true",
                    help="proceed on a shallow clone; boundary hits are stored as null, not dates")
    a = ap.parse_args()

    sha = git(a.repo, "rev-parse", a.ref).stdout.strip()
    if not sha:
        print(f"::error::cannot resolve {a.ref} in {a.repo}")
        return 2

    # A shallow clone makes `git log -1 -- <path>` return the SHALLOW BOUNDARY commit for every
    # file it did not see change, so every file gets the same timestamp and the gate reports a
    # fleet-wide "everything changed after the run". That happened on 2026-12-10 and produced
    # three false claims (243 stale / 0 fresh, a "53,640-file mass commit", "parent had 0
    # workflows") before it was caught. Refuse, rather than produce a plausible wrong answer.
    shallow_file = os.path.join(a.repo, ".git", "shallow")
    boundary = set()
    if os.path.exists(shallow_file):
        boundary = set(open(shallow_file, encoding="utf-8").read().split())
    if boundary and not a.allow_shallow:
        print(f"::error::{a.repo} is a shallow clone ({len(boundary)} boundary commits). "
              f"`git log -1 -- <path>` would return the boundary commit for every untouched file. "
              f"Fetch full history, or pass --allow-shallow and expect NULLs, not timestamps.")
        return 2
    files = [p for p in git(a.repo, "ls-tree", "--name-only", a.ref, ".github/workflows/")
             .stdout.splitlines() if p.endswith((".yml", ".yaml"))]

    state = {"ref": a.ref, "sha": sha, "shallow": bool(boundary),
             "boundary_commits": len(boundary), "files": {}}
    if os.path.exists(a.out):
        try:
            prev = json.load(open(a.out, encoding="utf-8"))
            if prev.get("sha") == sha:                      # resume only against the same commit
                state["files"] = prev.get("files", {})
        except Exception:
            pass

    todo = [p for p in files if p not in state["files"]]
    t0 = time.time()
    done = 0
    for p in todo:
        if time.time() - t0 > a.budget_seconds:
            break
        out = git(a.repo, "log", "-1", "--format=%H|%cI", a.ref, "--", p).stdout.strip()
        csha, _, iso = out.partition("|")
        # A hit on a boundary commit is NOT the file's last change - it is where history stops.
        state["files"][p] = None if (not iso or csha in boundary) else iso
        done += 1
        if done % 25 == 0:
            os.makedirs(os.path.dirname(a.out), exist_ok=True)
            json.dump(state, open(a.out, "w", encoding="utf-8"), indent=1)

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(state, open(a.out, "w", encoding="utf-8"), indent=1)
    left = len([p for p in files if p not in state["files"]])
    print(f"{a.ref}@{sha[:10]}: {len(state['files'])}/{len(files)} workflow files timed, "
          f"{left} left, {done} in {time.time()-t0:.1f}s -> {a.out}")
    return 0 if left == 0 else 3


if __name__ == "__main__":
    sys.exit(main())
