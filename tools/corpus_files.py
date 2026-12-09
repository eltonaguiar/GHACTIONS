#!/usr/bin/env python3
"""Shared: list a repository's TRACKED files, and find a usable git.

Why this module exists
----------------------
Two corpus tools needed "what does this repo actually contain". The first version of each walked the
working directory with os.walk, and each was wrong in the same way within a day of the other:

  tools/count_artifacts.py  reported 39 PR folders while the published corpus tracked 1 - the other 38
                            existed only in a collector's working tree, never committed.
  tools/count_reviews.py    reported 24 slugs without a review while CI measured 23 - an untracked
                            WORKFLOWS/<slug> directory on the working tree counted as a real one.

The lesson is not "remember to use git ls-files", it is that a per-tool fix does not survive the next
tool. The rule lives here once, so a corpus count has exactly one definition of "contains".

`git_exe()` exists because on this Windows host `git` on PATH resolves to a wrapper that raises
PermissionError, while CI needs plain `git`; the first candidate that answers wins.
"""
import os
import subprocess

_GIT = None


def git_exe():
    global _GIT
    if _GIT:
        return _GIT
    for cand in (os.environ.get("CORPUS_GIT"), "git", r"C:\Program Files\Git\cmd\git.exe"):
        if not cand:
            continue
        try:
            r = subprocess.run([cand, "--version"], capture_output=True, text=True, timeout=60)
            if r.returncode == 0:
                _GIT = cand
                return cand
        except (OSError, subprocess.SubprocessError):
            continue
    raise SystemExit("no working git binary found (set CORPUS_GIT)")


def tracked_files(root, repo):
    """Paths git tracks under `repo`, relative to `repo`. Raises if the tree is not a repository."""
    rel = os.path.relpath(repo, root).replace("\\", "/")
    r = subprocess.run([git_exe(), "-C", root, "ls-files", "-z", "--", rel],
                       capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise SystemExit("git ls-files failed in " + root + ": " + (r.stderr or "").strip()[:200])
    out = []
    for p in r.stdout.split("\0"):
        if not p:
            continue
        q = p.replace("\\", "/")
        i = q.find(rel + "/")
        out.append(q[i + len(rel) + 1:] if i >= 0 else q)
    return out
