#!/usr/bin/env python3
"""Every non-green verdict must say where its output goes.

Why this exists
---------------
On 2026-12-09 five rows carried SILENT_FAILURE and each failed in a different place along the same
three-link chain: `workflow -> file -> reader`.

  claude-gainer-tracker   writes a file, 20 readers, the file holds `picks: []`
  blacklist-reconciler    writes a file nobody reads
  cross-db-audit          writes a file that is not committed (404 on main)
  worldclass-intelligence computes a bundle and drops it with the runner
  worldclass-pipeline     one API POST succeeded, another errored under continue-on-error

"It ran successfully" says nothing about whether the number reached the page, so the corpus now
requires a SILENT_FAILURE / RED / COST_DEFECT row to record `output_chain` with the file it writes,
whether that file exists on main, how many non-writer readers reference it, and which link is broken.

  --check      exit 1 when a required row has no usable output_chain
  --self-test  prove the check rejects a row with the field removed
"""
import argparse, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF = os.path.join(ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca", "WORKFLOWS")
# 2026-12-10: MASKED was missing from this set while the corpus counts it as a defect verdict (a green run whose
# failed step was hidden). Four MASKED rows - claude-gainer-ml-live, gha-quality-framework, multi-asset-scanner,
# pick-data-quality-gate - therefore never had to say where their output goes, and the gate reported "all 15 rows"
# against a population of 19. A rule that covers three of the four defect tokens is a rule with a hole in it.
NEEDS_CHAIN = {"SILENT_FAILURE", "RED", "COST_DEFECT", "MASKED"}
REQUIRED = ("writes", "on_main", "non_writer_readers", "state")
STATES = {"orphaned", "empty-producer", "uncommitted", "dropped", "partial-api", "none", "unknown"}


def rows():
    out = []
    for slug in sorted(os.listdir(WF)):
        p = os.path.join(WF, slug, "meta.json")
        if not os.path.exists(p):
            continue
        try:
            out.append((slug, json.load(open(p, encoding="utf-8"))))
        except Exception as exc:
            out.append((slug, {"_load_error": str(exc)}))
    return out


def problems(data):
    bad = []
    for slug, m in data:
        if m.get("_load_error"):
            bad.append(f"{slug}: meta.json unreadable ({m['_load_error']})")
            continue
        if m.get("verdict") not in NEEDS_CHAIN:
            continue
        ch = m.get("output_chain")
        if not isinstance(ch, dict):
            bad.append(f"{slug}: {m.get('verdict')} with no output_chain")
            continue
        missing = [k for k in REQUIRED if k not in ch]
        if missing:
            bad.append(f"{slug}: output_chain missing {missing}")
            continue
        if not isinstance(ch.get("writes"), str) or not ch["writes"].strip():
            bad.append(f"{slug}: output_chain.writes is empty")
        if not isinstance(ch.get("non_writer_readers"), int):
            bad.append(f"{slug}: output_chain.non_writer_readers is not an integer")
        if ch.get("state") not in STATES:
            bad.append(f"{slug}: output_chain.state {ch.get('state')!r} not in {sorted(STATES)}")
    return bad


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    data = rows()
    if a.self_test:
        if problems(data):
            print("::error::self-test: the untouched corpus already fails --check, so the test proves nothing")
            for p in problems(data)[:5]:
                print("   ", p)
            return 1
        victim = next(((s, m) for s, m in data if m.get("verdict") in NEEDS_CHAIN), None)
        if not victim:
            print("::error::self-test: no SILENT_FAILURE/RED/COST_DEFECT row exists to strip")
            return 1
        slug, m = victim
        broken = dict(m); broken.pop("output_chain", None)
        if not problems([(slug, broken)]):
            print("::error::self-test: a row with output_chain removed was accepted")
            return 1
        print(f"self-test ok: removing output_chain from {slug} is rejected")
        return 0
    bad = problems(data)
    for b in bad:
        print("::error::output chain not recorded -", b)
    if not bad:
        n = sum(1 for _, m in data if m.get("verdict") in NEEDS_CHAIN)
        print(f"output chain recorded for all {n} SILENT_FAILURE/RED/COST_DEFECT/MASKED rows")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
