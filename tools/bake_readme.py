#!/usr/bin/env python3
"""Bake the measured counts into the corpus entry point (readme.txt) and fail when they drift.

readme.txt is the first file an agent is told to read. Its numbers were hand-typed: on 2026-12-09 it
still said "442 (341 scheduled, 36 main, 44 dispatch, 21 residue)" and "426 GREEN_VERIFIED, 8 RED,
3 SKIPPED, 4 BY_DESIGN, 1 SILENT_FAILURE" while INDEX.json held 458 rows with
404 GREEN_VERIFIED / 7 SILENT_FAILURE / 1 RED. A stale entry point is worse than none: every agent that
trusts it starts from the wrong work queue.

Numbers come from INDEX.json only; prose is never touched.
  --bake       rewrite the generated lines
  --check      exit 1 when readme.txt disagrees with INDEX.json
  --self-test  prove the check rejects a deliberately stale readme
"""
import argparse, datetime, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = os.path.join(ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca")
INDEX = os.path.join(CORPUS, "INDEX.json")
README = os.path.join(CORPUS, "readme.txt")
ORDER = ["GREEN_VERIFIED", "PROVISIONAL_GREEN", "BY_DESIGN", "NEVER_RAN", "SILENT_FAILURE", "RED",
         "COST_DEFECT", "SKIPPED"]


def head_sha():
    """Short HEAD sha, or "" when it cannot be determined (better than publishing 'unknown')."""
    env = os.environ.get("GITHUB_SHA", "").strip()
    if env:
        return env[:10]
    for exe in ("git", r"C:\Program Files\Git\cmd\git.exe"):
        try:
            out = subprocess.run([exe, "rev-parse", "--short=10", "HEAD"], cwd=ROOT,
                                 capture_output=True, text=True, timeout=30).stdout.strip()
            if out:
                return out
        except Exception:
            continue
    return ""


def expected():
    idx = json.load(open(INDEX, encoding="utf-8"))
    counts = idx.get("counts") or {}
    verds = idx.get("verdicts") or {}
    total = len(idx.get("workflows") or []) or sum(counts.values())
    wf = (f"Workflows         : {total} ({counts.get('scheduled', 0)} scheduled, "
          f"{counts.get('main', 0)} main, {counts.get('dispatch', 0)} dispatch, "
          f"{counts.get('residue', 0)} residue)")
    cov = ", ".join(f"{verds[k]} {k}" for k in ORDER if verds.get(k)) or "no verdicts recorded"
    sha = head_sha()
    cap = (f"Captured          : "
           f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}"
           + (f" at head {sha}" if sha else ""))
    return {"captured": cap, "workflows": wf, "coverage": f"Current coverage: {cov}."}


def bake_text(text, exp):
    text = re.sub(r"^Captured\s+:.*$", exp["captured"], text, count=1, flags=re.M)
    text = re.sub(r"^Workflows\s+:.*$", exp["workflows"], text, count=1, flags=re.M)
    text = re.sub(r"^Current coverage:.*$", exp["coverage"], text, count=1, flags=re.M)
    return text


def check_text(text, exp):
    """Return a list of problems; empty means the readme agrees with INDEX.json."""
    problems = []
    for key, pat in (("workflows", r"^Workflows\s+:.*$"), ("coverage", r"^Current coverage:.*$")):
        m = re.search(pat, text, flags=re.M)
        if not m:
            problems.append(f"{key} line missing")
        elif m.group(0) != exp[key]:
            problems.append(f"{key} line: {m.group(0)!r} != {exp[key]!r}")
    return problems


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--bake", action="store_true")
    g.add_argument("--check", action="store_true")
    g.add_argument("--self-test", action="store_true")
    a = ap.parse_args()

    if a.self_test:
        # The fixture is synthetic on purpose. This test used to start from the live readme.txt, so
        # any INDEX.json change without a re-bake failed it with "the unmodified readme already fails
        # --check, so the test proves nothing" - and because the readme check runs AFTER this step,
        # a stale readme was reported as a broken test and the real gate never ran. Testing the
        # checker here and the file in the next step keeps each failure naming its own cause.
        exp = {
            "captured": "Captured          : 2026-01-01T00:00:00Z at head 0000000000",
            "workflows": "Workflows         : 464 (341 scheduled, 43 main, 50 dispatch, 30 residue)",
            "coverage": "Current coverage: 395 GREEN_VERIFIED, 5 RED.",
        }
        good = "\n".join([exp["captured"], exp["workflows"], exp["coverage"]]) + "\n"
        if check_text(good, exp):
            print("::error::self-test: the fixture itself does not pass --check, so the test proves nothing")
            return 1
        stale = re.sub(r"^Workflows\s+:.*$", "Workflows         : 1 (1 scheduled, 0 main, 0 dispatch, 0 residue)",
                       good, count=1, flags=re.M)
        if stale == good:
            print("::error::self-test: could not construct a stale readme (no Workflows line)")
            return 1
        if not check_text(stale, exp):
            print("::error::self-test: a stale Workflows line was accepted")
            return 1
        missing = re.sub(r"^Current coverage:.*$\n?", "", good, count=1, flags=re.M)
        if missing == good:
            print("::error::self-test: could not construct a readme with no coverage line")
            return 1
        if not check_text(missing, exp):
            print("::error::self-test: a missing coverage line was accepted")
            return 1
        live = check_text(open(README, encoding="utf-8").read(), expected())
        if live:
            print("::warning::readme.txt is stale against INDEX.json (%d line(s) drift); the next step --check fails on it"
                  % len(live))
        print("self-test ok: a stale Workflows line and a missing coverage line are rejected")
        return 0

    exp = expected()
    text = open(README, encoding="utf-8").read()
    if a.bake:
        open(README, "w", encoding="utf-8", newline="\n").write(bake_text(text, exp))
        print("readme baked:", exp["workflows"], "|", exp["coverage"])
        return 0
    problems = check_text(text, exp)
    for p in problems:
        print("::error::readme.txt disagrees with INDEX.json -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
