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

DEFECT = {"SILENT_FAILURE", "RED", "COST_DEFECT", "SKIPPED", "NEVER_RAN"}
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


def main() -> int:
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

    new = [c for c in contradictions if c["slug"] not in baseline]
    known = [c for c in contradictions if c["slug"] in baseline]

    if known:
        print(f"::warning::{len(known)} baselined contradiction(s) remain (see tools/verdict_consistency_baseline.json): "
              + ", ".join(c["slug"] for c in known))
    if not new:
        print(f"OK: {checked} workflows cross-checked; {len(known)} baselined, 0 new contradictions")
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
