#!/usr/bin/env python3
"""Keep `_state/validated-fixes.json` honest: recompute its summary and enforce the rubric.

Why this exists
---------------
The file is written by hand ("generated_by": "hermes audit loop") and nothing recomputes its `summary` block. On
2026-12-10 it held **9 entries of which 7 met the rubric** - a run id and a cited log line - while `summary` said
`validated: 2, pending: 1, reviewed_no_fix: 1` and a note reading "both entries carry a run id ...". The counted number
was five behind the file it describes, because the summary was written once and never regenerated.

That matters more than a stale count. "No fix without a validation run" is the corpus's central rule, and this file is
where the rule is recorded; a summary that says 2 validated when 7 are is the same defect the corpus exists to catch,
sitting inside the record of its own fixes.

Usage
-----
    python tools/refresh_validated_fixes.py --write      # recompute summary, stamp generated_at
    python tools/refresh_validated_fixes.py --check      # exit 1 on a stale summary or a rubric violation
    python tools/refresh_validated_fixes.py --self-test
"""
import argparse, json, os, re, sys
from datetime import datetime, timezone

RUN_ID = re.compile(r"\b4\d{10}\b")
VALIDATED = "GREEN_VERIFIED"
PENDING = "PENDING_VALIDATION"
NO_FIX = "REVIEWED_NO_FIX"


def tally(entries):
    """validated counts only entries that clear the rubric - a verdict of GREEN_VERIFIED is not enough on its own."""
    validated = pending = no_fix = 0
    for e in entries:
        v = str(e.get("verdict"))
        if v == VALIDATED and RUN_ID.search(str(e.get("validation_run") or "")) and str(e.get("cited_log_line") or "").strip():
            validated += 1
        elif v == VALIDATED:
            pending += 1          # claims a fix but cannot show the run: reads as pending, never as validated
        elif v == PENDING:
            pending += 1
        elif v == NO_FIX:
            no_fix += 1
    return {"validated": validated, "pending": pending, "reviewed_no_fix": no_fix}


def rubric_violations(entries):
    """A validated fix must cite a run id and a log line. Naming the entry is the point - a count hides which one."""
    bad = []
    for e in entries:
        if str(e.get("verdict")) != VALIDATED:
            continue
        slug = e.get("slug") or e.get("workflow")
        if not RUN_ID.search(str(e.get("validation_run") or "")):
            bad.append(f"{slug}: GREEN_VERIFIED with no run id in validation_run ({e.get('validation_run')!r})")
        if not str(e.get("cited_log_line") or "").strip():
            bad.append(f"{slug}: GREEN_VERIFIED with no cited_log_line")
    return bad


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def check(path, write):
    obj = load(path)
    entries = obj.get("entries") or []
    want = tally(entries)
    bad = rubric_violations(entries)
    stale = {k: (obj.get("summary", {}).get(k), want[k]) for k in want if obj.get("summary", {}).get(k) != want[k]}
    if write:
        obj["summary"] = want
        obj["generated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(obj, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        print(f"validated-fixes summary written: {want} over {len(entries)} entries")
        return 0
    if stale:
        print(f"::error::_state/validated-fixes.json summary is stale vs its own {len(entries)} entries: {stale}")
    for b in bad:
        print(f"::error::{b}")
    if not stale and not bad:
        print(f"validated-fixes: {len(entries)} entries, summary matches ({want}), every validated fix cites a run and a log line")
        return 0
    return 1


def _self_test():
    import tempfile, shutil
    d = tempfile.mkdtemp()
    try:
        good = {"verdict": VALIDATED, "slug": "a", "validation_run": "48438966266", "cited_log_line": "Pushed successfully on attempt 1"}
        norun = {"verdict": VALIDATED, "slug": "b", "validation_run": "", "cited_log_line": "x"}
        pend = {"verdict": PENDING, "slug": "c"}
        nofix = {"verdict": NO_FIX, "slug": "d", "cited_log_line": "y"}
        entries = [good, norun, pend, nofix]
        t = tally(entries)
        if t != {"validated": 1, "pending": 2, "reviewed_no_fix": 1}:
            print(f"::error::self-test: tally {t}")
            return 1
        if not rubric_violations(entries):
            print("::error::self-test: a GREEN_VERIFIED entry with no run id was not flagged")
            return 1
        p = os.path.join(d, "v.json")
        json.dump({"entries": entries, "summary": {"validated": 99, "pending": 0, "reviewed_no_fix": 0}}, open(p, "w"))
        if check(p, write=False) == 0:
            print("::error::self-test: a stale summary passed --check")
            return 1
        # --write fixes the COUNT, not the evidence: a GREEN_VERIFIED entry with no run id must still fail afterwards.
        check(p, write=True)
        if check(p, write=False) == 0:
            print("::error::self-test: --write silenced a rubric violation instead of only recomputing the summary")
            return 1
        # with only rubric-clean entries, --write must converge to a passing --check
        clean = [good, pend, nofix]
        json.dump({"entries": clean, "summary": {"validated": 0, "pending": 0, "reviewed_no_fix": 0}}, open(p, "w"))
        check(p, write=True)
        if check(p, write=False) != 0:
            print("::error::self-test: --write did not converge on a clean file")
            return 1
        print("self-test OK: rubric counted (not asserted), violations named and not silenced by --write, stale summary rejected, --write converges")
        return 0
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description="recompute and verify _state/validated-fixes.json")
    ap.add_argument("--root", default=".")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    g.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    path = os.path.join(a.root, "eltonaguiar", "findtorontoevents_antigravity.ca", "_state", "validated-fixes.json")
    if not os.path.exists(path):
        print(f"::error::no such file: {path}")
        return 1
    return check(path, a.write)


if __name__ == "__main__":
    sys.exit(main())
