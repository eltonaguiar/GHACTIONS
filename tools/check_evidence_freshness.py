#!/usr/bin/env python3
"""Flag corpus verdicts whose evidence predates the last change to their own workflow file.

A verdict says "on run N, this workflow did X". If the file changed AFTER run N, the verdict
describes code that no longer exists - which is exactly how four rows on 2026-12-10 were diagnosed
as broken when main already carried the fix (fred_macro.py, rapid-validation env indentation,
strategy-performance-no-regression, quant-auditor-fast-pr).

Inputs (both required, neither costs API quota):
  _state/workflow-mtimes-origin-main.json   from tools/collect_workflow_mtimes.py
  INDEX.json                                the corpus rows

Verdicts excluded from the check, with a reason: BY_DESIGN (never ran / reusable), NEVER_RAN (no
evidence run to go stale), and rows with no evidence run at all (reported as `unknown`, never as
passing - per this corpus's rule that absence of evidence is not evidence).

Usage:
  python tools/check_evidence_freshness.py --check        # exit 1 if any verdict is stale
  python tools/check_evidence_freshness.py                # report only
  python tools/check_evidence_freshness.py --self-test    # negative tests
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORP = os.path.join(HERE, "eltonaguiar", "findtorontoevents_antigravity.ca")
MT = os.path.join(CORP, "_state", "workflow-mtimes-origin-main.json")
EXEMPT = {"BY_DESIGN", "NEVER_RAN"}


def classify(rows, mtimes):
    """Return (stale, fresh, unknown) lists. Pure function so --self-test can exercise it."""
    stale, fresh, unknown = [], [], []
    for r in rows:
        v = (r.get("verdict") or "").upper()
        if v in EXEMPT:
            continue
        run = (r.get("last_completed_run") or {}).get("at")
        path = r.get("path") or (".github/workflows/" + (r.get("file") or ""))
        changed = mtimes.get(path)
        if not run or not changed:
            unknown.append((r.get("slug"), v, run, changed))
            continue
        (stale if changed > run else fresh).append((r.get("slug"), v, run, changed))
    return stale, fresh, unknown


def self_test():
    rows = [
        {"slug": "s1", "verdict": "RED", "path": ".github/workflows/a.yml",
         "last_completed_run": {"at": "2026-12-09T10:00:00Z"}},
        {"slug": "s2", "verdict": "GREEN_VERIFIED", "path": ".github/workflows/b.yml",
         "last_completed_run": {"at": "2026-12-10T10:00:00Z"}},
        {"slug": "s3", "verdict": "RED", "path": ".github/workflows/missing.yml",
         "last_completed_run": {"at": "2026-12-09T10:00:00Z"}},
        {"slug": "s4", "verdict": "BY_DESIGN", "path": ".github/workflows/a.yml",
         "last_completed_run": {"at": "2026-12-09T10:00:00Z"}},
    ]
    mt = {".github/workflows/a.yml": "2026-12-10T09:00:00Z",
          ".github/workflows/b.yml": "2026-12-01T00:00:00Z"}
    stale, fresh, unknown = classify(rows, mt)
    ok = True
    def chk(name, cond):
        nonlocal ok
        print(("  PASS " if cond else "  FAIL ") + name)
        ok = ok and cond
    chk("file changed AFTER the run is STALE", [s[0] for s in stale] == ["s1"])
    chk("file older than the run is FRESH", [s[0] for s in fresh] == ["s2"])
    chk("missing mtime is UNKNOWN, never fresh", [u[0] for u in unknown] == ["s3"])
    chk("BY_DESIGN is exempt, not stale", "s4" not in [s[0] for s in stale])
    chk("total rows accounted for (3 of 4, one exempt)", len(stale) + len(fresh) + len(unknown) == 3)
    print("self-test:", "OK" if ok else "FAILED")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--limit", type=int, default=40)
    a = ap.parse_args()
    if a.self_test:
        return self_test()

    if not os.path.exists(MT):
        print(f"::error::no mtime map at {MT} - run tools/collect_workflow_mtimes.py first")
        return 2
    m = json.load(open(MT, encoding="utf-8"))
    # A map built from a shallow clone stamps the shallow boundary commit on every untouched file,
    # which reads as "everything changed after every run". Refuse it: a gate fed by a known-bad
    # measurement must announce that, never silently produce a number.
    if m.get("shallow"):
        print(f"::error::the mtime map came from a SHALLOW clone ({m.get('boundary_commits')} boundary "
              f"commits) - boundary hits are indistinguishable from real changes at the file level. "
              f"Rebuild it against a full history; until then this gate cannot answer.")
        return 2
    rows = json.load(open(os.path.join(CORP, "INDEX.json"), encoding="utf-8"))["workflows"]
    stale, fresh, unknown = classify(rows, m.get("files", {}))
    print(f"mtime map: {m.get('ref')}@{str(m.get('sha'))[:10]} covering {len(m.get('files', {}))} files")
    print(f"stale {len(stale)} | fresh {len(fresh)} | unknown {len(unknown)} (of {len(rows)} rows, "
          f"exempt: BY_DESIGN/NEVER_RAN)")
    if stale:
        print("\nSTALE - the workflow file changed after the run this verdict cites:")
        for s in sorted(stale, key=lambda x: x[3], reverse=True)[:a.limit]:
            print(f"  {s[0][:44]:46} {s[1]:16} run {s[2][:16]}  file changed {s[3][:16]}")
    if unknown and a.check:
        print("\nUNKNOWN rows are not passes; they need an mtime or a run date before a verdict "
              "can be called current.")
    return 1 if (a.check and stale) else 0


if __name__ == "__main__":
    sys.exit(main())
