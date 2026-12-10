#!/usr/bin/env python3
"""Every `paths:` entry in a workflow trigger must be able to match a real file.

A path filter that matches nothing is a trigger that can never fire — the same
class of defect as a gate that cannot fail. This gate reads each workflow's
stored `latest/workflow.yml`, extracts the positive entries from every `paths:`
list under `on:`, and asks whether ANY file in the target ref matches.

Two things it gets right that earlier ad-hoc passes did not:

  1. **`**` semantics.** `fnmatch` has none: `audit_trail/**/*.py` there requires a
     literal `**` segment and matches nothing, which produced 11 false findings.
     Here `**/` -> `(?:.*/)?` and `**` -> `.*`.
  2. **Negations.** `!docs/**` is an exclude, never a file. Skipped, not counted.
  3. **A fresh tree.** The first pass used a stale local clone and reported 6 dead
     filters where 4 were clone lag. This gate takes its file list from a ref you
     pass in — use `origin/main` after `git fetch`, never a working tree.

Known residue is allowlisted with a reason, so the gate is a ratchet: the count
may go down, never up.

Usage:
  python3 tools/check_push_path_filters.py --tree-ref origin/main --repo-root <clone>
  python3 tools/check_push_path_filters.py --self-test
"""
import argparse, json, os, re, subprocess, sys

# (slug, glob) -> why it is allowed to match nothing
ALLOW = {
    ("battle_test", ".github/workflows/battle_test.yml"):
        "workflow is state=deleted in Actions; the file on disk is battle_test.yml.retired",
    ("ci-tests", "conftest.py"):
        "no root conftest.py exists; tests/** already covers tests/conftest.py, so this entry is redundant not dangerous",
    ("torontoevent-backtest-and-deploy-roocode", ".github/workflows/torontoevent-backtest-and-deploy-ROOCODE.yml"):
        "that file exists only as disabled/torontoevent-backtest-and-deploy-ROOCODE.yml.disabled",
    ("hypothesis-registry-guard", "tools/hypothesis_registry*.py"):
        "fixed in PR #2080 (-> tools/hypothesis/**); drop this row once it merges",
    # The gitignored-artifact class (same mechanism as strategy-performance-no-regression):
    # a generated file cannot appear in a push diff, so a paths: filter naming it never fires.
    ("asset-class-freshness-watchdog", "audit_dashboard/data/dashboard_data.json"):
        "GITIGNORED (.gitignore:222) and 404 on main; the push filter can never fire - needs an un-ignore or a different trigger",
    ("quant-auditor-fast-pr", "audit_dashboard/data/dashboard_data.json"):
        "GITIGNORED (.gitignore:222) and 404 on main; same mechanism - only the pull_request leg can ever match",
    ("quant-auditor-fast-pr", ".claude/agents/quant-performance-auditor-fast.md"):
        "404 on main; the file was moved or renamed - filter is stale",
    ("strategy-performance-no-regression", "alpha_engine/data/strategy_performance.json"):
        "GITIGNORED (.gitignore:684) and 404 on main; the workflow's own header already says it 'CANNOT FIRE, EVER'",
}
CEILING = 8  # allowlist size is a ratchet: measured 8 on 2026-12-10, may go down, not up


def glob_to_re(g):
    out, i = [], 0
    while i < len(g):
        if g.startswith("**/", i):
            out.append("(?:.*/)?"); i += 3; continue
        if g.startswith("**", i):
            out.append(".*"); i += 2; continue
        c = g[i]
        out.append("[^/]*" if c == "*" else "[^/]" if c == "?"
                   else "\\" + c if c in ".+()[]{}|^$\\" else c)
        i += 1
    return re.compile("^" + "".join(out) + "$")


def positive_globs(doc):
    """Every positive entry in every paths:/paths-ignore: list under on:."""
    on = doc.get("on", doc.get(True))
    if not isinstance(on, dict):
        return []
    out = []
    for trig, body in on.items():
        if not isinstance(body, dict):
            continue
        for key in ("paths", "paths-ignore"):
            for g in body.get(key) or []:
                if isinstance(g, str) and not g.startswith("!"):
                    out.append(g)
    return out


def dead_globs(workflows, files, allow=None):
    allow = ALLOW if allow is None else allow
    findings = []
    for slug, doc in workflows:
        for g in positive_globs(doc):
            rx = glob_to_re(g)
            if not any(rx.match(f) for f in files):
                if (slug, g) not in allow:
                    findings.append({"slug": slug, "glob": g})
    return findings


def load_workflows(corpus):
    import yaml
    out = []
    wdir = os.path.join(corpus, "WORKFLOWS")
    if not os.path.isdir(wdir):
        return out
    for slug in sorted(os.listdir(wdir)):
        for cand in (os.path.join(wdir, slug, "latest", "workflow.yml"),
                     os.path.join(wdir, slug, "workflow.yml")):
            if os.path.exists(cand):
                try:
                    d = yaml.safe_load(open(cand, encoding="utf-8", errors="replace").read())
                except Exception:
                    d = None
                if isinstance(d, dict):
                    out.append((slug, d))
                break
    return out


def list_files(repo_root, ref):
    r = subprocess.run(["git", "-C", repo_root, "ls-tree", "-r", "--name-only", ref],
                       capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        raise SystemExit(f"cannot list {ref}: {r.stderr.strip()[:200]}")
    return r.stdout.splitlines()


def selftest():
    """Negative-capable: each case must come out the way it is labelled."""
    W = [("w1", {"on": {"push": {"paths": ["a/*.py", "!docs/**"]}}}),
         ("w2", {"on": {"push": {"paths": ["nope/**"]}}}),
         ("w3", {"on": {"push": {"paths": ["a/deep/x.py"]}}}),
         ("w4", {"on": {"pull_request": {"paths": ["a/**/*.py"]}}})]
    files = ["a/one.py", "a/deep/x.py"]
    cases = [
        ("glob that matches is not flagged", [], dead_globs(W[:1], files)),
        ("glob that matches nothing is flagged", ["nope/**"], [f["glob"] for f in dead_globs(W[1:2], files)]),
        ("negation is skipped, not flagged", [], dead_globs(W[:1], files)),
        ("plain path that exists is not flagged", [], dead_globs(W[2:3], files)),
        ("**/ matches zero directories", [], dead_globs(W[3:], files)),
        ("**/ matches one directory", [], dead_globs(W[3:], ["a/deep/x.py"])),
        ("an empty file list flags positives, not negations", ["a/*.py"],
         [f["glob"] for f in dead_globs(W[:1], [])]),
        ("allowlist suppresses a known residue row", [],
         [f["glob"] for f in dead_globs(W[1:2], files, allow={("w2", "nope/**")})]),
    ]
    bad = 0
    for label, want, got in cases:
        ok = got == want
        bad += not ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + ("" if ok else f"  want={want} got={got}"))
    print(f"self-test: {len(cases)-bad}/{len(cases)}")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    _root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    _repo = os.path.join(_root, "eltonaguiar", "findtorontoevents_antigravity.ca")
    ap.add_argument("--corpus", default=_repo if os.path.isdir(os.path.join(_repo, "WORKFLOWS")) else _root)
    ap.add_argument("--repo-root", default=None)
    ap.add_argument("--tree-ref", default="origin/main")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return selftest()
    if not a.repo_root:
        raise SystemExit("--repo-root is required: this gate will not read a working tree")
    files = list_files(a.repo_root, a.tree_ref)
    if not files:
        print("UNKNOWN: empty file list — refusing to report a vacuous pass")
        return 2
    wfs = load_workflows(a.corpus)
    if not wfs:
        print("UNKNOWN: no stored workflow.yml under WORKFLOWS/")
        return 2
    findings = dead_globs(wfs, files)
    print(f"ref {a.tree_ref}: {len(files)} files | {len(wfs)} workflows | "
          f"positive globs with no match: {len(findings)} | allowlisted residue: {len(ALLOW)} | ceiling {CEILING}")
    for f in findings:
        print(f"  DEAD  {f['slug']:38} {f['glob']}")
    # findings here are already allowlisted-filtered: ANY is a new defect, not a budget
    if findings:
        print(f"FAIL: {len(findings)} dead path filter(s) not in the allowlist - a trigger that cannot fire")
        return 1
    if len(ALLOW) > CEILING:
        print(f"FAIL: allowlist grew to {len(ALLOW)} (ceiling {CEILING}) - residue may shrink, not grow")
        return 1
    print(f"OK: 0 unallowlisted dead filters; {len(ALLOW)} known residue rows carry a named fix")
    return 0


if __name__ == "__main__":
    sys.exit(main())
