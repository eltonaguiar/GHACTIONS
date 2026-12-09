#!/usr/bin/env python3
"""Fail when INDEX.json's verdict contradicts the review document it is derived from.

Why this exists
---------------
On 2026-12-09 INDEX.json carried 10 GREEN_VERIFIED verdicts whose own review documents say
SILENT_FAILURE - and 7 of those documents record the post-merge side effect as pending
("[ ] verified post-merge validation run"). The page (which renders data/workflows.json) still
showed SILENT_FAILURE, so the corpus's two surfaces disagreed and nothing failed.

validate-corpus.yml checks JSON validity and conflict markers. It does not check that a verdict
agrees with the evidence file beside it. A corpus whose authoritative index can contradict its own
reviews is the defect this repository exists to catch.

Rule
----
For every workflow, collect the verdict tokens written in its review documents
(WORKFLOWS/<slug>/{reviews,latest,triage}/*REVIEW*). If INDEX.json's verdict is GREEN_VERIFIED and
any review document states a defect verdict (SILENT_FAILURE / RED / COST_DEFECT / SKIPPED /
NEVER_RAN), that is a contradiction: exit 1.

Both directions of remediation are legitimate; the gate does not pick one:
  * the promotion was real -> update the review document to GREEN_VERIFIED and cite the post-merge
    run id that proves it (the corpus's own rubric: a verdict cites a run id and a log line);
  * the promotion was not real -> revert INDEX.json to the verdict its reviews support.

Usage:  python tools/check_verdict_consistency.py            # exit 1 on any contradiction
        python tools/check_verdict_consistency.py --list     # also print clean rows count
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
INDEX = CORPUS / "INDEX.json"
WF = CORPUS / "WORKFLOWS"

# MASKED is another token for the defect SILENT_FAILURE names: a green run with a failed step hidden behind
# `| tee` or a swallowed exit. 2026-12-09 it appeared on 2 rows (multi-asset-scanner, pick-data-quality-gate) and
# this set did not know it, so a GREEN_VERIFIED row contradicted by a MASKED review would have passed the gate.
DEFECT = {"SILENT_FAILURE", "MASKED", "RED", "COST_DEFECT", "SKIPPED", "NEVER_RAN"}
VERDICT_RE = re.compile(r"\*{0,2}Verdict:?\*{0,2}\s*\**([A-Z][A-Z_]{3,})")
RUNID_RE = re.compile(r"\b(4[0-9]{9,10})\b")
PENDING_RE = re.compile(r"\[ \]\s*verified post-merge|pending merge|pending merge of linked", re.I)


def review_text(slug: str) -> str:
    out = []
    base = WF / slug
    for sub in ("reviews", "latest", "triage"):
        d = base / sub
        if not d.is_dir():
            continue
        for f in sorted(d.iterdir()):
            if f.is_file() and f.name.upper().startswith("REVIEW"):
                try:
                    out.append(f.read_text(encoding="utf-8", errors="replace"))
                except OSError:
                    pass
    return "\n".join(out)


SITE_DATA = ROOT / "data" / "workflows.json"


def surface_drift(baseline: dict) -> tuple[list, list, int]:
    """Compare the page's render source (data/workflows.json) to INDEX.json per slug.

    The page does not read INDEX.json: it renders data/workflows.json. On 2026-12-09 that file was
    last built 04:35 and INDEX.json last reconciled 05:01, so the page was showing 3 COST_DEFECT and
    14 SILENT_FAILURE while INDEX declared 0 and 7. Both surfaces are published, so a disagreement
    between them is the corpus contradicting itself in public.
    """
    if not SITE_DATA.exists():
        return [], [], 0
    site = {w.get("slug"): w.get("verdict") for w in json.loads(SITE_DATA.read_text(encoding="utf-8"))["workflows"]}
    index = {w.get("slug"): w.get("verdict") for w in json.loads(INDEX.read_text(encoding="utf-8"))["workflows"]}
    drift, baselined_drift = [], []
    for slug in sorted(set(site) & set(index)):
        if site[slug] != index[slug]:
            (baselined_drift if slug in baseline else drift).append((slug, site[slug], index[slug]))
    return drift, baselined_drift, len(set(site) & set(index))


def _set_root(root) -> None:
    """Repoint the module's globals at another corpus root.

    The gate started with its paths computed at import time, which made it impossible to test: a fixture tree
    could not be addressed without editing the module. --root exists so the check can be run against a
    deliberately contradictory tree - without that, "the gate passes" and "the gate cannot see anything" look
    identical.
    """
    global ROOT, CORPUS, INDEX, WF, SITE_DATA
    ROOT = Path(root).resolve()
    CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
    INDEX = CORPUS / "INDEX.json"
    WF = CORPUS / "WORKFLOWS"
    SITE_DATA = ROOT / "data" / "workflows.json"


def _self_test() -> int:
    """Prove the gate rejects a contradictory tree and accepts a consistent one.

    Driven as a subprocess: main() reads the module globals, and this test must run on a tree that is not the
    corpus. Two fixtures, same shape, one field different.
    """
    import json as _j, os, tempfile, subprocess as _sp, sys as _sys
    tmp = tempfile.mkdtemp()
    corpus = os.path.join(tmp, "eltonaguiar", "findtorontoevents_antigravity.ca")
    os.makedirs(os.path.join(corpus, "WORKFLOWS", "fixture", "reviews"))
    with open(os.path.join(corpus, "INDEX.json"), "w") as fh:
        _j.dump({"workflows": [{"slug": "fixture", "verdict": "GREEN_VERIFIED"}]}, fh)
    review = os.path.join(corpus, "WORKFLOWS", "fixture", "reviews", "REVIEW.md")

    def run():
        return _sp.run([_sys.executable, os.path.abspath(__file__), "--root", tmp],
                       capture_output=True, text=True)

    with open(review, "w") as fh:
        fh.write("**Verdict:** SILENT_FAILURE\n\nRun 48000000000.\n")
    bad = run()
    if bad.returncode == 0:
        print("::error::self-test: INDEX says GREEN_VERIFIED, the review says SILENT_FAILURE, and the gate passed")
        return 1
    with open(review, "w") as fh:
        fh.write("**Verdict:** GREEN_VERIFIED\n\nPromoted on run 48000000000.\n")
    ok = run()
    if ok.returncode != 0:
        print("::error::self-test: a consistent tree was rejected (rc=%d) %s"
              % (ok.returncode, ((ok.stdout or "") + (ok.stderr or ""))[-300:]))
        return 1
    print("self-test OK: contradictory tree rejected, consistent tree accepted")
    return 0


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description="Fail when INDEX.json's verdict contradicts its review documents.")
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--list", action="store_true", help="accepted for compatibility; the summary already prints counts")
    ap.add_argument("--self-test", action="store_true",
                    help="prove the gate rejects a contradicting review and accepts a consistent one")
    a = ap.parse_args(argv)
    if a.self_test:
        return _self_test()
    if a.root != str(ROOT):
        _set_root(a.root)
    if not INDEX.exists():
        print(f"::error::INDEX.json not found at {INDEX}")
        return 2
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    rows = index.get("workflows") or []

    baseline_path = ROOT / "tools" / "verdict_consistency_baseline.json"
    baseline = {}
    if baseline_path.exists():
        try:
            baseline = json.loads(baseline_path.read_text(encoding="utf-8")).get("baselined", {})
        except Exception as exc:  # a broken baseline must not silently disable the gate
            print(f"::error::cannot parse {baseline_path}: {exc}")
            return 2

    contradictions = []
    checked = 0
    for w in rows:
        slug = w.get("slug")
        verdict = w.get("verdict")
        if not slug or not verdict:
            continue
        text = review_text(slug)
        if not text:
            continue
        checked += 1
        stated = {m.group(1) for m in VERDICT_RE.finditer(text)}
        # A document that itself states GREEN_VERIFIED has recorded the promotion - it is not a
        # contradiction, even if it also quotes the earlier defect verdict. Only a review that never
        # says green while INDEX does is the defect this gate exists for.
        if verdict == "GREEN_VERIFIED" and "GREEN_VERIFIED" not in stated:
            stated_defects = stated & DEFECT
        else:
            stated_defects = set()
        if stated_defects:
            contradictions.append(
                {
                    "slug": slug,
                    "index": verdict,
                    "review": ",".join(sorted(stated_defects)),
                    "pending": bool(PENDING_RE.search(text)),
                    "run_ids": len(set(RUNID_RE.findall(text))),
                }
            )

    # A row declared NEVER_RAN that carries a completed run is self-contradictory. Found 2026-12-09 on two
    # workflow_call helpers whose last_completed_run was minutes old; they had been filed NEVER_RAN because they
    # never run *standalone*, which is what BY_DESIGN is for.
    never_ran_with_run = []
    for w in rows:
        if w.get("verdict") != "NEVER_RAN":
            continue
        at = (w.get("last_completed_run") or {}).get("at")
        if at:
            never_ran_with_run.append((w.get("slug"), at, w.get("event_type")))
    if never_ran_with_run:
        print(f"::error::{len(never_ran_with_run)} row(s) are verdict NEVER_RAN but carry a completed run:")
        for slug, at, ev in never_ran_with_run:
            print(f"  NEVER_RAN-with-run {slug}: last_completed_run.at={at} event_type={ev}")
        print("  either the verdict is wrong (workflow_call helpers should be BY_DESIGN) or the run record is")
        return 1

    # A gate that cross-checks 8 of 458 rows and reports "0 contradictions" is not checking anything. On 2026-12-09 the
    # working tree briefly lost 3,235 files (still intact in HEAD) and this gate went from "458 workflows cross-checked,
    # 22 baselined" to "8 cross-checked, 0 baselined" and STILL exited 0. Coverage is now an assertion: if fewer than
    # half the INDEX rows have any review text, the corpus's evidence layer is missing and that is the finding.
    if rows and checked * 2 < len(rows):
        print(f"::error::only {checked} of {len(rows)} workflows have any review text - the evidence layer is missing, "
              f"so this run cannot certify verdicts")
        print("  a coverage floor is enforced (>=50%); restore the review documents or investigate the tree")
        return 1

    new = [c for c in contradictions if c["slug"] not in baseline]
    known = [c for c in contradictions if c["slug"] in baseline]

    if known:
        print(f"::warning::{len(known)} baselined contradiction(s) remain (see tools/verdict_consistency_baseline.json): "
              + ", ".join(c["slug"] for c in known))
    drift, baselined_drift, compared = surface_drift(baseline)
    if baselined_drift:
        print(f"::warning::{len(baselined_drift)} baselined page/index verdict difference(s) remain "
              f"(page renders data/workflows.json, corpus declares INDEX.json)")
    if drift:
        print(f"::error::{len(drift)} workflow(s) have different verdicts in data/workflows.json (the page's render source) and INDEX.json")
        print()
        print(f"{'workflow':<34}{'page says':<20}{'INDEX says':<20}")
        for slug, a, b in drift:
            print(f"{slug:<34}{str(a):<20}{str(b):<20}")
        print()
        print("Rebuild data/workflows.json from INDEX.json, or correct INDEX.json. The page renders the former.")
        return 1
    if not new:
        print(f"OK: {checked} workflows cross-checked; {len(known)} baselined, 0 new contradictions; "
              f"{compared} page/index verdicts compared, {len(baselined_drift)} baselined as drifted")
        return 0
    contradictions = new

    print(f"::error::{len(contradictions)} workflow(s) carry a GREEN_VERIFIED verdict while their own review documents state a defect verdict")
    print()
    print(f"{'workflow':<30}{'INDEX says':<16}{'review says':<18}{'pending side-effect':<21}run ids cited")
    for c in contradictions:
        print(f"{c['slug']:<30}{c['index']:<16}{c['review']:<18}"
              f"{('YES' if c['pending'] else 'no'):<21}{c['run_ids']}")
    print()
    print("Remediate one way:")
    print("  * if the promotion is real  -> update the review document to GREEN_VERIFIED and cite the post-merge run id")
    print("  * if the promotion is not   -> revert INDEX.json to the verdict its reviews support")
    return 1


if __name__ == "__main__":
    sys.exit(main())
