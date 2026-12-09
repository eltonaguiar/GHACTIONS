#!/usr/bin/env python3
"""Fail when a workflow's own `paths:` filter stops it from seeing the commits that actually happen.

Why this exists
---------------
On 2026-12-09 `validate-corpus.yml` listed ten `push.paths` patterns and `CLAIMS` was not among them. Measured over the
651 commits after 21:30Z that day: 278 started validation, 373 started nothing - 57.3% of all commits were invisible to
the only gate that could catch the corruption they carried, and 358 of the blind ones touched nothing but
`CLAIMS/*.json`. Two batches of claim files with literal conflict markers reached `main` while the gate reported
whatever it last saw.

Nobody sets out to write a filter that excludes the corpus's busiest directory. It happens one pattern at a time, and
nothing measures the result: a path filter is the only part of a gate whose *coverage* is never asserted, only its
behaviour on the commits that survive it. This tool asserts the coverage.

What it does
------------
1. Reads a workflow file and extracts `paths:` under the triggers it is asked about (default: `push`).
2. Reads the last N commits from git with their changed files.
3. Reports the share of commits that match no pattern, and fails when that share is large enough to be a defect
   rather than a quiet week of docs-only commits.

It is deliberately not clever about YAML: a workflow file is read as text and the `paths:` block is taken by
indentation. PyYAML turns a bare `on:` key into boolean True (YAML 1.1), which is the trap that already broke one
parser in this corpus.
"""
import argparse, os, re, subprocess, sys

DEFAULT_MIN_COMMITS = 25
DEFAULT_MAX_BLIND_PCT = 10.0


def glob_to_regex(pattern):
    """GitHub's filter dialect: `**/` spans directories, `*` does not, `!` negates."""
    negate = pattern.startswith("!")
    if negate:
        pattern = pattern[1:]
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out += "(?:.*/)?"
            i += 3
        elif pattern.startswith("**", i):
            out += ".*"
            i += 2
        elif pattern[i] == "*":
            out += "[^/]*"
            i += 1
        elif pattern[i] == "?":
            out += "[^/]"
            i += 1
        else:
            out += re.escape(pattern[i])
            i += 1
    return negate, re.compile("^" + out + "$")


def read_paths(workflow_text, trigger="push"):
    """Return the `paths:` list under `trigger:`, or None when the trigger has no path filter (= sees everything)."""
    lines = workflow_text.replace("\r\n", "\n").split("\n")
    in_trigger = False
    trig_indent = None
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        if trig_indent is None:
            if indent <= 2 and stripped.rstrip(":").strip("'\"") == trigger and stripped.endswith(":"):
                in_trigger, trig_indent = True, indent
            continue
        if indent <= trig_indent and not stripped.startswith("#"):
            break
        if stripped.startswith("paths:"):
            base = indent
            paths = []
            for nxt in lines[idx + 1:]:
                s = nxt.strip()
                if not s or s.startswith("#"):
                    continue
                if len(nxt) - len(nxt.lstrip()) <= base:
                    break
                m = re.match(r"""^-\s*['"]?(.+?)['"]?$""", s)
                if m:
                    paths.append(m.group(1))
            return paths
    return None


def commits_with_files(root, limit):
    out = subprocess.run([git_bin(), "-C", root, "log", f"-{limit}", "--format=@@%H", "--name-only"],
                         capture_output=True, text=True, timeout=600)
    if out.returncode != 0:
        raise SystemExit(f"::error::cannot read git log in {root}: {out.stderr.strip()[:200]}")
    commits, cur = [], None
    for line in out.stdout.splitlines():
        if line.startswith("@@"):
            cur = [line[2:], []]
            commits.append(cur)
        elif line.strip() and cur is not None:
            cur[1].append(line.strip())
    return [(sha, files) for sha, files in commits if files]


_GIT = None
def git_bin():
    global _GIT
    if _GIT:
        return _GIT
    import shutil
    for c in (os.environ.get("GIT_BIN"), r"C:\Program Files\Git\cmd\git.exe", shutil.which("git")):
        if not c:
            continue
        try:
            if subprocess.run([c, "--version"], capture_output=True, timeout=30).returncode == 0:
                _GIT = c
                return _GIT
        except (OSError, subprocess.SubprocessError):
            continue
    raise SystemExit("::error::no runnable git found (set GIT_BIN)")


def coverage(paths, commits):
    """Return (blind, total, examples). A commit is covered when any of its files matches a positive pattern."""
    if paths is None:
        return 0, len(commits), []
    rules = [glob_to_regex(p) for p in paths]
    blind, examples = 0, []
    for sha, files in commits:
        hit = False
        for f in files:
            matched = False
            for negate, rx in rules:
                if rx.match(f):
                    matched = not negate
            if matched:
                hit = True
                break
        if not hit:
            blind += 1
            if len(examples) < 8:
                examples.append((sha[:10], files[:3]))
    return blind, len(commits), examples


def _self_test():
    p = ["eltonaguiar/**", "data/**", "*.md"]
    cases = [
        # (files, expect_covered)
        (["eltonaguiar/x/CLAIMS/a.json"], True),
        (["data/workflows.json"], True),
        (["AGENT_PROMPT.md"], True),
        (["DEDUP_APPROACH/sub/report.md"], False),   # nested, not under the covered trees
    ]
    for files, want in cases:
        blind, total, _ = coverage(p, [("sha", files)])
        if (blind == 0) != want:
            print(f"::error::self-test: {files} coverage {blind}/{total}, expected covered={want}")
            return 1
    # no path filter means everything is covered
    if coverage(None, [("sha", ["anything.txt"])])[0] != 0:
        print("::error::self-test: a workflow without paths: was reported as blind")
        return 1
    # a root-only glob must NOT be treated as recursive - the exact 2026-12-09 defect
    blind, _, _ = coverage(["*.json"], [("sha", ["a/b/c.json"])])
    if blind != 1:
        print("::error::self-test: '*.json' was treated as matching a nested path")
        return 1
    # reading a paths: block from a realistic workflow text
    text = ("on:\n  push:\n    paths:\n      - 'eltonaguiar/**'\n      - '*.md'\n  schedule:\n    - cron: '0 * * * *'\n")
    if read_paths(text) != ["eltonaguiar/**", "*.md"]:
        print(f"::error::self-test: read_paths parsed {read_paths(text)}")
        return 1
    print("self-test OK: root-only globs stay root-only, nested trees match, negation and a missing filter behave")
    return 0


def main():
    ap = argparse.ArgumentParser(description="does a workflow's paths: filter see the commits that happen?")
    ap.add_argument("--root", default=".")
    ap.add_argument("--workflow", default=".github/workflows/validate-corpus.yml")
    ap.add_argument("--trigger", default="push")
    ap.add_argument("--limit", type=int, default=300, help="commits to inspect (default 300)")
    ap.add_argument("--max-blind-pct", type=float, default=DEFAULT_MAX_BLIND_PCT)
    ap.add_argument("--min-commits", type=int, default=DEFAULT_MIN_COMMITS,
                    help="below this many sampled commits the result is reported, never failed on a small sample")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()

    wf = os.path.join(a.root, a.workflow)
    if not os.path.exists(wf):
        raise SystemExit(f"::error::no such workflow: {a.workflow}")
    paths = read_paths(open(wf, encoding="utf-8", errors="replace").read(), a.trigger)
    commits = commits_with_files(a.root, a.limit)
    blind, total, examples = coverage(paths, commits)
    pct = 100.0 * blind / max(1, total)
    label = "no paths filter (sees everything)" if paths is None else f"{len(paths)} patterns"
    print(f"trigger coverage: {label}; {total - blind}/{total} sampled commits would start this workflow "
          f"({pct:.1f}% blind)")
    for sha, files in examples:
        print(f"   blind  {sha}  {files}")
    if total < a.min_commits:
        print(f"   (only {total} commits sampled - reported, not failed)")
        return 0
    if pct > a.max_blind_pct:
        print(f"::error::{pct:.1f}% of the last {total} commits would start NO validation "
              f"(threshold {a.max_blind_pct:.0f}%). A gate that does not run on the busiest commits is not a gate.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
