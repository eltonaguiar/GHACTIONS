#!/usr/bin/env python3
"""Generate data/workflows.json - the file the page actually renders - from INDEX.json.

Why this exists
---------------
`check_verdict_consistency.py` says, on any disagreement:

    Rebuild data/workflows.json from INDEX.json, or correct INDEX.json. The page renders the former.

Until 2026-12-10 nothing could rebuild it. `build_index.py` writes INDEX.json/INDEX.md; `refresh_meta.py --workflows`
takes a path; `bake_page_numbers.py` reads the file. So the corpus's own rule - never hand-edit derived data - had no
compliant path for the one artefact a machine reader sees, and every verdict correction ended in a bespoke script.
That is the same shape as the page-literal manifest: a surface no generator owns is a surface that drifts.

What it does
------------
INDEX.json is authoritative. The page needs a subset of each row (it drops `final_state`, `last_verified_run_id`,
`feature_disabled_note` and the top-level `final_states` block) plus recomputed aggregates. Deterministic by
construction: keys sorted alphabetically, aggregates sorted by count then name, `indent=1`, no trailing newline - the
exact shape the existing file has, so `--check` can assert byte equality rather than "looks the same".

Usage
-----
    python tools/refresh_page_data.py --write     # regenerate
    python tools/refresh_page_data.py --check     # exit 1 if the file is not what --write would emit
    python tools/refresh_page_data.py --self-test # prove --check detects drift
"""
import argparse, json, os, subprocess, sys
from collections import Counter

# The page renders these row keys, in this (alphabetical) order. INDEX rows carry three more that the page does not use.
PAGE_ROW_KEYS = [
    "category", "claimed_by", "cost", "crons", "event_type", "file", "last_completed_run", "path",
    "priority", "priority_quadrant", "reviewed_at", "shard", "slug", "triggers", "verdict", "verdict_note",
    "workflow_state",
]
TOP_SCALARS = ["derived_from", "repo", "repo_url", "schema"]


def _ordered(counter):
    """count desc, then name asc - the order the existing file uses and therefore the only order --check accepts."""
    return {k: v for k, v in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))}


def build(index_obj):
    rows = []
    for r in index_obj["workflows"]:
        rows.append({k: r.get(k) for k in PAGE_ROW_KEYS})
    agg = {
        "counts": _ordered(Counter(str(r.get("category")) for r in rows)),
        "verdicts": _ordered(Counter(str(r.get("verdict")) for r in rows)),
        "quadrants": _ordered(Counter(str(r.get("priority_quadrant")) for r in rows)),
        "event_types": _ordered(Counter(str(r.get("event_type")) for r in rows)),
    }
    out = {"cost_totals": index_obj.get("cost_totals"),
           **{k: agg[k] for k in ("counts",)},
           **{k: index_obj.get(k) for k in TOP_SCALARS}}
    for k in ("event_types", "quadrants"):
        out[k] = agg[k]
    out["verdicts"] = agg["verdicts"]
    out["workflows"] = rows
    # alphabetical top-level order, the shape the file has had since it was first written
    return {k: out[k] for k in sorted(out)}


def render(obj):
    return json.dumps(obj, indent=1, ensure_ascii=False)


def make_or_check(root, write):
    repo = os.path.join(root, "eltonaguiar", "findtorontoevents_antigravity.ca")
    with open(os.path.join(repo, "INDEX.json"), encoding="utf-8") as fh:
        idx = json.load(fh)
    want = render(build(idx))
    target = os.path.join(root, "data", "workflows.json")
    if write:
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(want)
        print(f"page data written: {len(idx['workflows'])} rows -> data/workflows.json")
        return 0
    try:
        have = open(target, encoding="utf-8").read()
    except OSError:
        print("::error::data/workflows.json is missing - run --write")
        return 1
    if have == want:
        print(f"page data current: {len(idx['workflows'])} rows match what INDEX.json generates")
        return 0
    have_obj = json.loads(have) if have.strip() else {}
    diff = []
    hb = {r.get("slug"): r for r in have_obj.get("workflows", [])}
    for r in build(idx)["workflows"]:
        o = hb.get(r["slug"], {})
        # Compare EVERY key, not a fixed list. A hardcoded subset reported
        # "(0 difference(s))" when only `verdict_note` had changed (2026-12-10), which is
        # unactionable: the gate said stale and named nothing.
        for k in sorted(set(r) | set(o)):
            if o.get(k) != r.get(k):
                a, b = str(o.get(k)), str(r.get(k))
                # Show where they diverge, not two long prefixes that look identical.
                at = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
                lo = max(0, at - 24)
                diff.append(f"{r['slug']}: page {k} differs at char {at}: "
                            f"page ...{a[lo:at + 60]!r} != INDEX ...{b[lo:at + 60]!r}")
    for k in ("verdicts", "counts", "quadrants", "event_types"):
        if have_obj.get(k) != build(idx).get(k):
            diff.append(f"aggregate {k} differs")
    if not diff:
        at = next((i for i in range(min(len(have), len(want))) if have[i] != want[i]), min(len(have), len(want)))
        diff.append(f"byte-level difference at offset {at} with no differing key "
                    f"(have {len(have)} bytes, want {len(want)}) - likely ordering or formatting")
    print(f"::error::data/workflows.json is stale against INDEX.json ({len(diff)} difference(s)); run --write")
    for d in diff[:12]:
        print(f"   {d}")
    return 1


def _self_test():
    import tempfile, shutil
    root = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(root, "eltonaguiar", "findtorontoevents_antigravity.ca"))
        os.makedirs(os.path.join(root, "data"))
        idx = {"schema": "x", "repo": "r", "repo_url": "u", "derived_from": {"a": 1}, "cost_totals": {"minutes": 1.0},
               "workflows": [
                   {"slug": "a", "verdict": "RED", "category": "main", "event_type": "push",
                    "priority_quadrant": "Q1", "workflow_state": "active", "final_state": "X", "file": "a.yml"},
                   {"slug": "b", "verdict": "GREEN_VERIFIED", "category": "scheduled", "event_type": "schedule",
                    "priority_quadrant": "Q2", "workflow_state": "active", "final_state": "Y", "file": "b.yml"},
               ]}
        json.dump(idx, open(os.path.join(root, "eltonaguiar", "findtorontoevents_antigravity.ca", "INDEX.json"), "w"))
        if make_or_check(root, write=True) != 0:
            print("::error::self-test: --write failed")
            return 1
        if make_or_check(root, write=False) != 0:
            print("::error::self-test: a freshly written file failed --check")
            return 1
        # drift the verdict, the way a human edit or a stale file would
        p = os.path.join(root, "data", "workflows.json")
        obj = json.loads(open(p).read()); obj["workflows"][0]["verdict"] = "GREEN_VERIFIED"
        open(p, "w").write(json.dumps(obj, indent=1))
        if make_or_check(root, write=False) == 0:
            print("::error::self-test: --check accepted a page whose verdict contradicts INDEX.json")
            return 1
        print("self-test OK: --write is idempotent, --check accepts its own output and rejects a changed verdict")
        return 0
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description="generate the page's render source from INDEX.json")
    ap.add_argument("--root", default=".")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    g.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    return make_or_check(a.root, a.write)


if __name__ == "__main__":
    sys.exit(main())
