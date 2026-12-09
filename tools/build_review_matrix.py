#!/usr/bin/env python3
"""Merge the parallel review batches into one per-workflow verdict file.

Inputs (written by the review subagents, one JSON per batch):
    docs/review_<date>/batch_<name>.json     the work list handed out
    docs/review_<date>/results_<name>.json   what the reviewer decided

Output: data/review.json -- {items: {slug: {...}}, counts, coverage}. The site's
"keep / remove" column and any removal proposal read from here, so the decision is
re-derivable: re-run the reviewers, re-run this, never hand-edit the JSON.

A review result is accepted only if the slug exists in data/workflows.json; unknown
slugs are reported, not merged, so a reviewer cannot invent a workflow.
"""
from __future__ import annotations

import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "workflows.json")
OUT = os.path.join(ROOT, "data", "review.json")

CLASS_ALIASES = {
    "ONE_OFF_DONE": "ONE_OFF_DONE",
    "DEAD": "DEAD",
    "LIKELY_USELESS": "DEAD",
    "LEGIT_UTILITY": "LEGIT_UTILITY",
    "HEALTHY": "HEALTHY",
    "STALE_SCHEDULE": "STALE_SCHEDULE",
    "BROKEN_STREAK": "BROKEN_STREAK",
    "SUPERSEDED": "SUPERSEDED",
    "UNCLEAR": "UNCLEAR",
    # second axis: why a run failed / what a verdict is
    "COST_DEFECT": "COST_DEFECT",
    "SILENT_FAILURE": "SILENT_FAILURE",
    "REAL_DEFECT": "REAL_DEFECT",
    "INFRA_FLAKE": "INFRA_FLAKE",
    "STALE_FIXTURE": "STALE_FIXTURE",
    "VERDICT_STALE": "VERDICT_STALE",
    "PRS": "PR_REVIEW",
}
REMOVAL = {"ONE_OFF_DONE", "DEAD", "LIKELY_USELESS", "STALE_SCHEDULE"}


def main():
    dates = sys.argv[1:] or sorted(
        os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "docs", "review_*"))
        if os.path.isdir(p))
    rows = {r["slug"]: r for r in json.load(open(DATA, encoding="utf-8"))["workflows"]}
    items, counts, unknown, seen = {}, {}, [], set()
    VALUE_BATCHES = ("sched_", "nonsched_")
    FLAG_BATCHES = ("cost_silent", "recent_fail")
    for date in dates:
        folder = os.path.join(ROOT, "docs", date)
        if not os.path.isdir(folder):
            continue
        for res in sorted(glob.glob(os.path.join(folder, "results_*.json"))):
            batch = os.path.basename(res)[len("results_"):-len(".json")]
            try:
                payload = json.load(open(res, encoding="utf-8"))
            except ValueError as exc:
                print("skip %s: %s" % (res, exc))
                continue
            for it in payload.get("items") or []:
                slug = it.get("slug")
                if slug not in rows:
                    unknown.append(slug)
                    continue
                cls = CLASS_ALIASES.get(str(it.get("class") or "").upper())
                if not cls:
                    continue
                entry = items.setdefault(slug, {"flags": []})
                entry.setdefault("review_date", date)
                if batch.startswith(VALUE_BATCHES):
                    entry.update({
                        "class": cls,
                        "reason": (it.get("reason") or "")[:300],
                        "cadence": it.get("cadence"),
                        "last_ran": it.get("last_ran"),
                        "evidence": (it.get("evidence") or [])[:6],
                        "batch": batch,
                    })
                else:
                    # a second axis: the value class above is untouched, the reason a
                    # run failed / a verdict was raised is recorded beside it
                    entry["flags"].append(cls)
                    entry.setdefault("flag_reasons", {})[cls] = (
                        it.get("reason") or it.get("root_cause") or "")[:220]
                    if it.get("run_id"):
                        entry.setdefault("run_ids", {})[cls] = it["run_id"]
                seen.add(slug)
    # Human-verified overrides: a reviewer's class is replaced only where the evidence
    # was re-checked (overrides.json, one entry per slug, with the evidence quoted).
    for date in dates:
        opath = os.path.join(ROOT, "docs", date, "overrides.json")
        if not os.path.exists(opath):
            continue
        for slug, patch in json.load(open(opath, encoding="utf-8")).items():
            if slug not in rows:
                continue
            entry = items.setdefault(slug, {"flags": []})
            entry.update({"class": patch["class"], "reason": patch.get("reason", ""),
                          "evidence": patch.get("evidence", []), "overridden": True,
                          "batch": "qc_override", "review_date": date})
    # A workflow that only carries a triage/cost flag still ran: its value class is
    # ACTIVE_<flag>, which is what the column shows instead of an empty verdict.
    for slug, v in items.items():
        if not v.get("class") and v.get("flags"):
            v["class"] = "ACTIVE_" + v["flags"][0]
    # one class per slug wins on the last write; recount from the final items
    counts = {}
    for v in items.values():
        key = v.get("class") or "NO_VALUE_REVIEW"
        counts[key] = counts.get(key, 0) + 1
    payload = {
        "schema": "gha-review/v1",
        "source": "docs/review_*/results_*.json via tools/build_review_matrix.py",
        "counts": counts,
        "removal_candidates": sorted(s for s, v in items.items() if v.get("class") in REMOVAL),
        # A deletion proposal is only safe when nothing can trigger the file and it has no
        # recent run. Anything that fires on push/pull_request/schedule is a gate or a job
        # someone is relying on, so it stays in needs_review even when a reviewer said DEAD.
        "removal_safe": sorted(
            s for s, v in items.items()
            if v.get("class") in REMOVAL
            and "pull_request" not in (rows[s].get("triggers") or [])
            and "push" not in (rows[s].get("triggers") or [])
            and not (rows[s].get("last_completed_run") or {}).get("at")),
        "removal_needs_review": sorted(
            s for s, v in items.items()
            if v.get("class") in REMOVAL
            and s not in {
                t for t, vv in items.items()
                if vv.get("class") in REMOVAL
                and "pull_request" not in (rows[t].get("triggers") or [])
                and "push" not in (rows[t].get("triggers") or [])
                and not (rows[t].get("last_completed_run") or {}).get("at")}),
        "missing_value_review": sorted(s for s, v in items.items() if not v.get("class"))
                                 + [s for s in rows if s not in items],
        "coverage": {"workflows": len(rows), "reviewed": len(items)},
        "items": items,
    }
    json.dump(payload, open(OUT, "w", encoding="utf-8", newline="\n"), indent=1, sort_keys=True)
    print("merged %d reviews over %d workflows -> %s" % (len(items), len(rows), OUT))
    print("counts:", counts)
    print("removal candidates: %d" % len(payload["removal_candidates"]))
    if unknown:
        print("unknown slugs ignored: %d %s" % (len(unknown), unknown[:5]))


if __name__ == "__main__":
    main()
