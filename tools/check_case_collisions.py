#!/usr/bin/env python3
"""Fail when two tracked paths differ only by letter case.

Why this exists
---------------
On 2026-12-09 `origin/main` tracked both

    CLAIMS/rapid-validation-CLAUDECODE_Feb152026.json
    CLAIMS/rapid-validation-claudecode_feb152026.json

Git can store them; a case-insensitive filesystem (Windows, macOS) cannot. There the two names are one file, so every
`git checkout` writes one over the other and `git status` reports a modification that no command can clear:

    git checkout -- <file>   ->  still modified
    git rebase origin/main   ->  error: cannot rebase: You have unstaged changes

That cost six rebase attempts before the cause was visible, and it is invisible from inside the repository because git
is behaving correctly - the tree really does contain two distinct paths. Only a case-folded comparison sees it.

Detection must read git, not the filesystem: a filesystem walk cannot represent the collision it is looking for.
"""
import argparse, os, shutil, subprocess, sys

# `git` on PATH is not always runnable (a Windows agent host resolves it to a bundled copy that raises WinError 5),
# so probe candidates and use the first that answers --version.
_GIT = None
def git_bin():
    global _GIT
    if _GIT:
        return _GIT
    cands = [os.environ.get("GIT_BIN"), r"C:\Program Files\Git\cmd\git.exe",
             r"C:\Program Files (x86)\Git\cmd\git.exe", shutil.which("git")]
    for c in cands:
        if not c:
            continue
        try:
            if subprocess.run([c, "--version"], capture_output=True, timeout=30).returncode == 0:
                _GIT = c
                return _GIT
        except (OSError, subprocess.SubprocessError):
            continue
    raise SystemExit("::error::no runnable git found (set GIT_BIN)")


def tracked_paths(root):
    out = subprocess.run([git_bin(), "-C", root, "ls-tree", "-r", "--name-only", "HEAD"],
                         capture_output=True, text=True, timeout=300)
    if out.returncode != 0:
        # Not a git checkout (e.g. an exported tarball): say so instead of passing silently.
        raise SystemExit(f"::error::cannot read the git index at {root}: {out.stderr.strip()[:200]}")
    return [p for p in out.stdout.splitlines() if p]


def collisions(paths):
    by = {}
    for p in paths:
        by.setdefault(p.lower(), []).append(p)
    return {k: sorted(v) for k, v in by.items() if len(set(v)) > 1}


def _self_test():
    """Pure-function test - no git, no filesystem, so it runs identically on every host."""
    if len(collisions(["a/B.json", "a/b.json", "a/c.json"])) != 1:
        print("::error::self-test: a case-only pair was not detected")
        return 1
    if collisions(["a/b.json", "a/c.json", "A/"]):
        print("::error::self-test: distinct paths were reported as a collision")
        return 1
    if collisions(["docs/Readme.md"]) != {}:
        print("::error::self-test: a single path was reported as a collision")
        return 1
    # the real case this gate exists for
    pair = ["x/CLAIMS/rapid-validation-CLAUDECODE_Feb152026.json",
            "x/CLAIMS/rapid-validation-claudecode_feb152026.json"]
    if list(collisions(pair).values()) != [sorted(pair)]:
        print("::error::self-test: the 2026-12-09 duplicate was not detected")
        return 1
    print("self-test OK: case-only pairs detected (including the 2026-12-09 duplicate); distinct paths and singles pass")
    return 0


def main():
    ap = argparse.ArgumentParser(description="case-insensitive path collisions in the tracked tree")
    ap.add_argument("--root", default=".")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    found = collisions(tracked_paths(a.root))
    if not found:
        print("case collisions: none in the tracked tree")
        return 0
    print(f"case collisions: {len(found)} path(s) differ only by letter case")
    for k, v in found.items():
        print(f"::error:: {k}: tracked as {v} - a case-insensitive checkout can hold only one, so git status and")
        print(f"           git rebase will fail on a file nobody edited until one of the names is removed")
    return 1


if __name__ == "__main__":
    sys.exit(main())
