#!/usr/bin/env python3
"""DRAFT — assignment seed generator (freebuff-win proposal for DEDUP_APPROACH v2).

Not authoritative. Hermes/mercury-3 owns v2; this exists so the seed can be regenerated
mechanically instead of hand-typed, and so the defects freebuff reported on
`v2_final/gha_assignment_seed_all444.csv` (444-vs-457, P1 not derived from triggers,
double-counted `.disabled` rows, blank/parallel vocabularies) cannot recur.

Source of truth is the corpus machine index, not prose:
    <corpus>/INDEX.json            457 workflows, 9 shards, verdicts, final_state, cost
    <corpus>/WORKFLOWS/<slug>/      meta.json, workflow.yml (for file existence)

Enums are the ones the corpus already ships, so nothing new is invented:
    final_state : STABLE | ACTIVE_WORK | COST_ONLY | ONE_OFF_ARCHIVE   (DESIGN §4)
    verdict     : GREEN_VERIFIED | BY_DESIGN | NEVER_RAN | SILENT_FAILURE |
                  PROVISIONAL_GREEN | RED
    work_state  : open | in_progress | needs_review | done              (v2 §6)
    claim_state : free | held | stale | done

Usage:
    python build_assignment_seed.py --corpus <corpus> --out DRAFT_assignment_seed_v3.csv
    python build_assignment_seed.py --corpus <corpus> --verify   # compare to INDEX counts
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter, defaultdict

# GitHub-managed pseudo-workflows: no YAML in the repo, nothing an owner can fix.
PLATFORM_SLUGS = {"copilot", "dependabot-updates", "pages-build-deployment", "update-graph"}

FINAL_STATES = {"STABLE", "ACTIVE_WORK", "COST_ONLY", "ONE_OFF_ARCHIVE"}
WORK_STATES = {"open", "in_progress", "needs_review", "done"}

FIELDS = [
    "slug", "priority", "category", "trigger", "triggers_all", "crons",
    "verdict", "final_state", "workflow_state", "quadrant",
    "assignable", "assignee", "work_state", "claim_state",
    "dup_of", "shared_with", "file", "file_exists", "shard",
    "fail_pct", "runs", "minutes", "wasted_minutes", "last_run", "last_conclusion",
    "notes",
]


def load_index(corpus):
    path = os.path.join(corpus, "INDEX.json")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def priority_of(w, files_on_disk):
    """Derive the operator's ladder from triggers, never from a hand column.

    P1 = active and cron-triggered (fires without a human)
    P2 = active, not P1, and gates a branch (push / pull_request)
    P3 = everything else, incl. dispatch-only and residue -> necessity review
    PLATFORM = GitHub-managed, unownable
    """
    slug = w["slug"]
    if slug in PLATFORM_SLUGS:
        return "PLATFORM"
    if w.get("workflow_state") != "active":
        return "P3"
    trg = set(w.get("triggers") or [])
    if "schedule" in trg:
        return "P1"
    if trg & {"push", "pull_request"}:
        return "P2"
    return "P3"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--out", default="DRAFT_assignment_seed_v3.csv")
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args()

    idx = load_index(a.corpus)
    rows = idx["workflows"]
    files_on_disk = set()
    wf_dir = os.path.join(a.corpus, "WORKFLOWS")
    if os.path.isdir(wf_dir):
        for d in os.listdir(wf_dir):
            for name in ("workflow.yml", "workflow.yml.disabled"):
                p = os.path.join(wf_dir, d, name)
                if os.path.isfile(p):
                    files_on_disk.add(d)

    by_file = defaultdict(list)
    for w in rows:
        by_file[w.get("file") or ""].append(w["slug"])
    slug_set = {w["slug"] for w in rows}

    out = []
    for w in rows:
        slug = w["slug"]
        file_name = w.get("file") or ""
        priority = priority_of(w, files_on_disk)
        assignable = priority != "PLATFORM"

        # dup_of: a numeric-clone slug, or a disabled file's live twin.
        dup_of = ""
        if slug.endswith("-2") and slug[:-2] in slug_set:
            dup_of = slug[:-2]
        elif file_name.endswith(".disabled"):
            twin = file_name[: -len(".disabled")]
            if twin in by_file and [s for s in by_file[twin] if s != slug]:
                dup_of = ",".join(s for s in by_file[twin] if s != slug)

        shared = [s for s in by_file.get(file_name, []) if s != slug] if file_name else []

        final_state = w.get("final_state") or ""
        notes = []
        if priority == "PLATFORM":
            notes.append("github-managed; no repo YAML; not assignable")
        if dup_of:
            notes.append(f"duplicate of {dup_of}")
        if final_state not in FINAL_STATES:
            notes.append(f"final_state not in enum: {final_state!r}")
            final_state = ""
        if not w.get("triggers"):
            notes.append("no trigger data (not_in_api?)")

        cost = w.get("cost") or {}
        last = w.get("last_completed_run") or {}
        out.append({
            "slug": slug,
            "priority": priority,
            "category": w.get("category") or "",
            "trigger": w.get("event_type") or "",
            "triggers_all": "|".join(w.get("triggers") or []),
            "crons": w.get("crons") if w.get("crons") is not None else "",
            "verdict": w.get("verdict") or "",
            "final_state": final_state,
            "workflow_state": w.get("workflow_state") or "",
            "quadrant": w.get("priority_quadrant") or "",
            "assignable": "yes" if assignable and not dup_of else "no",
            "assignee": "",
            "work_state": "open" if assignable and not dup_of else "",
            "claim_state": "free" if assignable and not dup_of else "",
            "dup_of": dup_of,
            "shared_with": "|".join(shared),
            "file": file_name,
            "file_exists": "yes" if (file_name and os.path.isfile(
                os.path.join(a.corpus, "WORKFLOWS", slug, "workflow.yml"))) else "no",
            "shard": w.get("shard"),
            "fail_pct": cost.get("failure_pct", ""),
            "runs": cost.get("runs", ""),
            "minutes": cost.get("minutes", ""),
            "wasted_minutes": cost.get("wasted_minutes", ""),
            "last_run": last.get("id") or "",
            "last_conclusion": last.get("conclusion") or "",
            "notes": "; ".join(notes),
        })

    out.sort(key=lambda r: ({"P1": 0, "P2": 1, "P3": 2, "PLATFORM": 3}[r["priority"]],
                            -float(r["minutes"] or 0), r["slug"]))
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        wr.writeheader()
        wr.writerows(out)

    pc = Counter(r["priority"] for r in out)
    print(f"rows={len(out)}  {dict(pc)}")
    print(f"assignable={sum(1 for r in out if r['assignable']=='yes')} "
          f"dups={sum(1 for r in out if r['dup_of'])} "
          f"shared={sum(1 for r in out if r['shared_with'])} "
          f"blank_final_state={sum(1 for r in out if not r['final_state'])}")

    if a.verify:
        problems = 0
        if pc["PLATFORM"] != len(PLATFORM_SLUGS):
            print("MISMATCH platform count", pc["PLATFORM"]); problems += 1
        if len(out) != 457:
            print("MISMATCH total rows", len(out)); problems += 1
        p1_sched = sum(1 for r in out if r["priority"] == "P1")
        if p1_sched != idx["counts"]["scheduled"]:
            print(f"note: P1={p1_sched} vs corpus category scheduled={idx['counts']['scheduled']} "
                  f"(diff = disabled/residue carrying a cron trigger)")
        for r in out:
            if r["work_state"] and r["work_state"] not in WORK_STATES:
                print("MISMATCH work_state", r["slug"], r["work_state"]); problems += 1
        print("verify:", "OK" if not problems else f"{problems} problem(s)")
        return 1 if problems else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
