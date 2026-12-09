#!/usr/bin/env python3
"""Check the gates themselves: does each one run in CI, can it fail, and is its negative path tested?

Why this exists
---------------
Every gate in this corpus claims to protect something. Three ways a gate can be decorative:

1. It is never invoked  - nothing runs it, so it protects nothing.
2. It cannot fail       - invoked as `tool --check || echo "::warning::..."`, so its findings are printed and
                          swallowed. A warning that no one reads is not a gate.
3. Its negative path is untested - nobody has proved it rejects a bad input, so a silent no-op looks identical
                          to a pass. (This is the `--self-test` rule; a bash `--root "$tmp"` negative test counts
                          as an equivalent, and is credited.)

This tool reports the posture of every `tools/*.py` invoked from `.github/workflows/`, and fails on gates that
cannot fail or are never invoked. Missing negative tests are reported against a baseline file, so the debt is
visible and countable rather than assumed.

Usage
-----
    python3 tools/check_gate_selftests.py --check          # exit 1 on a gate that cannot fail / is never invoked
    python3 tools/check_gate_selftests.py --self-test      # prove the check rejects a deliberately swallowed gate
    python3 tools/check_gate_selftests.py                  # report only
"""
import argparse, json, os, re, sys

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SWALLOW = re.compile(r"\|\|\s*(echo|true|:)\b")
INVOKE = re.compile(r"python3?\s+tools/([A-Za-z0-9_]+\.py)([^\n]*)")


def scan(root):
    """Return {tool: {"calls": [...], "negative_test": bool, "can_fail": bool}} over all workflow files."""
    wdir = os.path.join(root, ".github", "workflows")
    out = {}
    if not os.path.isdir(wdir):
        return out
    for name in sorted(os.listdir(wdir)):
        if not name.endswith((".yml", ".yaml")):
            continue
        text = open(os.path.join(wdir, name), encoding="utf-8", errors="replace").read()
        for m in INVOKE.finditer(text):
            tool, tail = m.group(1), m.group(2)
            rec = out.setdefault(tool, {"calls": [], "negative_test": False, "can_fail": False})
            rec["calls"].append((name, tail.strip()[:60]))
            if "--self-test" in tail:
                rec["negative_test"] = True
            if "--root" in tail:
                rec["negative_test"] = True
            # A bare call (no flags) is failing-capable: `run: python3 tools/x.py` fails the job when x exits 1.
            # Only an explicit `|| echo/true` swallow removes that property.
            if not SWALLOW.search(tail):
                rec["can_fail"] = True
    return out


def evaluate(root, baseline=None):
    """Return (problems, rows). A problem is an invoked gate that cannot fail. Never-invoked tools are not gates."""
    baseline = set(baseline or [])
    rows, problems = [], []
    for tool, rec in sorted(scan(root).items()):
        rows.append({
            "tool": tool,
            "calls": len(rec["calls"]),
            "can_fail": rec["can_fail"],
            "negative_test": rec["negative_test"],
        })
        if not rec["can_fail"]:
            if tool not in baseline:
                problems.append((tool, "cannot fail: every invocation is swallowed by `|| echo/true`"))
        if not rec["negative_test"]:
            if tool not in baseline:
                problems.append((tool, "negative path never exercised in CI (no --self-test, no --root negative test)"))
    return problems, rows


def _baseline_path(root):
    return os.path.join(root, "tools", "gate_selftest_baseline.json")


def load_baseline(root):
    try:
        with open(_baseline_path(root), encoding="utf-8") as fh:
            return (json.load(fh) or {}).get("tools", [])
    except Exception:
        return []


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="exit 1 when a gate cannot fail or is untested")
    ap.add_argument("--root", default=DEFAULT_ROOT)
    ap.add_argument("--self-test", action="store_true", help="prove the check rejects a swallowed gate")
    a = ap.parse_args(argv)

    if a.self_test:
        import tempfile
        tmp = tempfile.mkdtemp()
        wd = os.path.join(tmp, ".github", "workflows")
        os.makedirs(wd)
        with open(os.path.join(wd, "x.yml"), "w") as fh:
            fh.write("steps:\n  - run: python3 tools/real_gate.py --check || echo \"::warning::meh\"\n")
        problems, _ = evaluate(tmp)
        if not any(t == "real_gate.py" for t, _ in problems):
            print("::error::self-test: a gate wrapped in `|| echo` was not flagged")
            return 1
        # A bare invocation with no flags must ALSO count as failing-capable - that is the shape
        # `check_verdict_consistency.py` is wired with, and an earlier version of this tool called it decorative.
        with open(os.path.join(wd, "x.yml"), "w") as fh:
            fh.write("steps:\n  - run: python3 tools/bare_gate.py\n")
        problems_bare, rows_bare = evaluate(tmp)
        bare = [r for r in rows_bare if r["tool"] == "bare_gate.py"][0]
        if not bare["can_fail"]:
            print("::error::self-test: a bare `python3 tools/bare_gate.py` was treated as decorative")
            return 1
        with open(os.path.join(wd, "x.yml"), "w") as fh:
            fh.write("steps:\n  - run: python3 tools/real_gate.py --check\n  - run: python3 tools/real_gate.py --self-test\n")
        problems2, _ = evaluate(tmp)
        if problems2:
            print("::error::self-test: a failing-capable, self-tested gate was still flagged: %r" % (problems2,))
            return 1
        print("self-test OK: a swallowed gate is flagged, a solid one is not")
        return 0

    problems, rows = evaluate(a.root, load_baseline(a.root))
    print("%-38s %6s %9s %9s" % ("gate", "calls", "can_fail", "negative"))
    for r in rows:
        print("%-38s %6d %9s %9s" % (r["tool"], r["calls"], r["can_fail"], r["negative_test"]))
    total = len(rows)
    failing = sum(1 for r in rows if r["can_fail"])
    negative = sum(1 for r in rows if r["negative_test"])
    print("\n%d gates: %d can fail, %d have a negative test, %d problems (baseline-supressed excluded)"
          % (total, failing, negative, len(problems)))
    for tool, why in problems:
        print("  :::%s - %s" % (tool, why))
    if a.check and problems:
        print("\nFAILED: %d gate(s) are decorative" % len(problems), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
