#!/usr/bin/env python3
"""Catch workflow names in reports that do not exist.

Why this exists
---------------
On 2026-12-09 I published "the 15 identical 48/day scanners" and listed them from memory beside a machine-computed
count. One of the fifteen, `sustained-momentum`, does not exist anywhere in the corpus - not in INDEX.json, not as a
slug, not as a file. A reader had no way to tell which of the fifteen were real.

The measured number was right; the enumeration next to it was prose. That is the defect shape this tool targets:
**a list of workflow names written by hand in a report.** The rule is deliberately narrow, because the broad version
is unusable:

  only lines that enumerate THREE OR MORE backticked slug-shaped tokens are checked

A single backticked token is usually a YAML key (`timeout-minutes`), an action (`setup-python`) or an HTML id
(`c-green-rubric`). Lines that enumerate three or more slugs are the ones that claim "these are the workflows", and
those are where a fabricated name does damage.

A token is exempt when it is listed in tools/report_slug_allowlist.json with a reason - job names inside a quoted log,
and workflows that exist only on a branch (which INDEX.json cannot know about).

Usage
    python3 tools/check_report_slugs.py              # exit 1 on an unknown name in an enumeration
    python3 tools/check_report_slugs.py --self-test   # prove it rejects a fabricated name
"""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "findtorontoevents_antigravity.ca"
CORPUS = os.path.join(ROOT, "eltonaguiar", REPO)
REPORTS = os.path.join(CORPUS, "reports")
ALLOW = os.path.join(ROOT, "tools", "report_slug_allowlist.json")
TOKEN = re.compile(r"`([a-z][a-z0-9]*(?:-[a-z0-9]+){1,6})`")
MIN_TOKENS = 3


def known_slugs():
    with open(os.path.join(CORPUS, "INDEX.json"), encoding="utf-8") as fh:
        return {w.get("slug") for w in json.load(fh).get("workflows", []) if w.get("slug")}


def page_element_ids(root):
    """Tokens that are an `id` in index.html are page elements, not workflow names.

    A report that documents the page's own baked ids ("c-guard-sched, c-guard-schedonly, ...") trips the 3+-slug
    enumeration rule for no reason. The precise exclusion is data, not a guess: if the page uses the token as an id,
    it cannot be a claim about a workflow. It also cannot be used to hide a fabricated workflow name, because that
    would require adding a matching id to the page - a visible change, not a quiet one.
    """
    try:
        with open(os.path.join(root, "index.html"), encoding="utf-8", errors="replace") as fh:
            html = fh.read()
    except OSError:
        return set()
    return set(re.findall(r'\bid="([a-z0-9][a-z0-9_.\-]*)"', html))


def allowlist():
    try:
        with open(ALLOW, encoding="utf-8") as fh:
            return set((json.load(fh) or {}).get("allowed", []))
    except Exception:
        return set()


def scan(reports_dir, slugs, allowed):
    """Return [(file, line, [unknown tokens])] for enumerations containing a name that is not a workflow."""
    out = []
    if not os.path.isdir(reports_dir):
        return out
    for name in sorted(os.listdir(reports_dir)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(reports_dir, name)
        with open(path, encoding="utf-8", errors="replace") as fh:
            for ln, line in enumerate(fh, 1):
                toks = [m.group(1) for m in TOKEN.finditer(line)]
                if len(toks) < MIN_TOKENS:
                    continue
                bad = [t for t in toks if t not in slugs and t not in allowed]
                if bad:
                    out.append((name, ln, bad))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)

    if a.self_test:
        import tempfile
        tmp = tempfile.mkdtemp()
        slugs = {"real-one", "real-two", "real-three"}
        with open(os.path.join(tmp, "r.md"), "w") as fh:
            fh.write("`real-one`, `real-two`, `sustained-momentum`\n")     # fabricated name in an enumeration
        bad = scan(tmp, slugs, set())
        if not bad:
            print("::error::self-test: a fabricated name in a three-slug enumeration was not flagged")
            return 1
        with open(os.path.join(tmp, "r.md"), "w") as fh:
            fh.write("`real-one`, `real-two`, `real-three`\n`timeout-minutes` alone\n")
        if scan(tmp, slugs, set()):
            print("::error::self-test: a clean enumeration (or a lone YAML key) was flagged")
            return 1
        with open(os.path.join(tmp, "r.md"), "w") as fh:
            fh.write("`real-one`, `real-two`, `branch-only-helper`\n")
        if scan(tmp, slugs, {"branch-only-helper"}):
            print("::error::self-test: an allowlisted name was flagged")
            return 1
        with open(os.path.join(tmp, "index.html"), "w") as fh:
            fh.write('<span id="c-guard-sched">1</span>')
        with open(os.path.join(tmp, "r.md"), "w") as fh:
            fh.write("`c-guard-sched`, `real-one`, `real-two`\n")
        # page_element_ids reads root/index.html; scan() itself takes the allowed set, so prove the exclusion there
        if scan(tmp, slugs, page_element_ids(tmp) | set()):
            print("::error::self-test: a token that is a page element id was flagged as a workflow name")
            return 1
        print("self-test OK: fabricated name flagged, clean enumeration passed, allowlisted name and page-id exempt")
        return 0

    slugs, allowed = known_slugs(), allowlist() | page_element_ids(ROOT)
    viol = scan(REPORTS, slugs, allowed)
    print("report slug check: %d known slugs, %d allowlisted" % (len(slugs), len(allowed)))
    if not viol:
        print("OK: every 3+ slug enumeration in reports/ names a workflow that exists")
        return 0
    print("::error::%d enumeration(s) name something that is not a workflow" % len(viol))
    for name, ln, bad in viol:
        print("  %s:%d -> %s" % (name, ln, ", ".join(bad)))
    print("\nEither the name is wrong, or the row is missing from INDEX.json, or it belongs in")
    print("tools/report_slug_allowlist.json with a stated reason (job name, branch-only workflow).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
