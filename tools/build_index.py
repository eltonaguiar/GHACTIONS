"""Rebuild INDEX.json / INDEX.md from WORKFLOWS/<slug>/meta.json.

meta.json is the source of truth; the index is derived, never hand-edited. Regenerating it
is safe at any time and is the only way two agents can be sure they are looking at the same
ordering.
"""
import argparse, json
from collections import Counter
from pathlib import Path

SEVERITY = ["RED", "SILENT_FAILURE", "COST_DEFECT", "STALE", "NEVER_RAN", "SKIPPED",
            "UNVERIFIABLE", "BY_DESIGN", "GREEN_VERIFIED"]


def _honest_verdict(repo: Path, meta: dict) -> str:
    """A green run is not a review: without a review file the label is provisional."""
    if meta.get("verdict") != "GREEN_VERIFIED":
        return meta.get("verdict")
    d = repo / "WORKFLOWS" / meta["slug"]
    has = list((d / "latest").glob("REVIEW.md")) or list((d / "reviews").glob("*.md"))
    return "GREEN_VERIFIED" if has else "PROVISIONAL_GREEN"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True)
    a = ap.parse_args()
    repo = Path(a.repo_dir)

    metas = []
    for p in sorted((repo / "WORKFLOWS").glob("*/meta.json")):
        metas.append(json.loads(p.read_text(encoding="utf-8")))

    rows = []
    for m in metas:
        c = m.get("cost") or {}
        rows.append({
            "slug": m["slug"], "file": m["file"], "path": m.get("path"),
            "category": m.get("category"), "shard": m.get("shard"),
            "triggers": m.get("triggers", []), "crons": m.get("crons", 0),
            "verdict": _honest_verdict(repo, m), "claimed_by": m.get("claimed_by"),
            "workflow_state": m.get("workflow_state", "unknown"),
            "event_type": m.get("event_type"), "priority_quadrant": m.get("priority_quadrant"),
            "priority": m.get("priority"),
            "reviewed_at": m.get("reviewed_at"),
            "last_completed_run": m.get("last_completed_run"),
            "cost": {
                "minutes": c.get("minutes"),
                "runs": c.get("runs"),
                "failure_pct": c.get("failure_pct"),
                "avg_minutes_per_run": c.get("avg_minutes_per_run"),
                "wasted_minutes": c.get("wasted_minutes"),
            } if c else None,
            "verdict_note": m.get("verdict_note", ""),
        })

    index = {
        "schema": "gha-index/v1",
        "repo": "eltonaguiar/findtorontoevents_antigravity.ca",
        "repo_url": "https://github.com/eltonaguiar/findtorontoevents_antigravity.ca",
        "derived_from": "WORKFLOWS/*/meta.json",
        "counts": dict(Counter(r["category"] for r in rows)),
        "verdicts": dict(Counter(r["verdict"] for r in rows)),
        "quadrants": dict(Counter(r["priority_quadrant"] for r in rows)),
        "event_types": dict(Counter(r["event_type"] for r in rows)),
        "cost_totals": {
            "minutes": round(sum((r["cost"] or {}).get("minutes") or 0 for r in rows), 1),
            "wasted_minutes": round(sum((r["cost"] or {}).get("wasted_minutes") or 0 for r in rows), 1),
            "workflows_with_cost": sum(1 for r in rows if r["cost"]),
        },
        "workflows": rows,
    }
    (repo / "INDEX.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8")

    ct = index["cost_totals"]
    lines = [
        "# eltonaguiar/findtorontoevents_antigravity.ca - workflow index",
        "",
        f"Source: {index['repo_url']}",
        f"Derived from `WORKFLOWS/*/meta.json` | {len(rows)} workflows | "
        f"{len(set(r['shard'] for r in rows))} shards",
        "",
        f"Verdicts: " + ", ".join(f"{k}={v}" for k, v in sorted(index["verdicts"].items())),
        "",
        "Quadrants: " + ", ".join(f"{k}={v}" for k, v in sorted(index["quadrants"].items()))
        + " - Q1 = failure>=10% and runs>=p75-of-source (fix first), Q2 = low fail/high runs (maintain), "
          "Q3 = high fail/low runs, Q4 = low/low, "
          "Q? = no usage data or sample too small (n<5, unmeasured - not low value); "
          "high runs = p75 of measured runs per source (tracker vs usage-export), floor n>=5",
        "",
        "Events: " + ", ".join(f"{k}={v}" for k, v in
                               sorted(index["event_types"].items(), key=lambda kv: -kv[1])),
        "",
        f"Cost (usage export): **{ct['minutes']:,.0f} minutes**, "
        f"**{ct['wasted_minutes']:,.0f} wasted on failures**, "
        f"{ct['workflows_with_cost']} workflows with cost data.",
        "",
        "Ordering inside a category is a work queue: RED -> SILENT_FAILURE -> COST_DEFECT -> "
        "STALE -> NEVER_RAN -> the rest. Claim the slug in `CLAIMS/` before spending API quota.",
        "",
    ]
    for cat in ("scheduled", "main", "dispatch", "residue"):
        group = [r for r in rows if r["category"] == cat]
        if not group:
            continue
        group.sort(key=lambda r: (SEVERITY.index(r["verdict"]) if r["verdict"] in SEVERITY else 99,
                                  -((r["cost"] or {}).get("wasted_minutes") or 0), r["slug"]))
        lines += [f"## {cat} ({len(group)})", "",
                  "| verdict | quadrant | event | workflow | shard | minutes | wasted | last run | claim |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for r in group:
            c = r["cost"] or {}
            mins = f"{c['minutes']:,.0f}" if c.get("minutes") is not None else "-"
            waste = f"{c['wasted_minutes']:,.0f}" if c.get("wasted_minutes") is not None else "-"
            rid = (r["last_completed_run"] or {}).get("id") or "-"
            lines.append(f"| {r['verdict']} | {r.get('priority_quadrant') or 'Q?'} | "
                         f"{r.get('event_type') or '?'} | `{r['slug']}` | {r['shard']} | "
                         f"{mins} | {waste} | {rid} | {r['claimed_by'] or '-'} |")
        lines.append("")
    (repo / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"index rebuilt: {len(rows)} workflows, verdicts={index['verdicts']}")
    print(f"cost totals: {ct}")


if __name__ == "__main__":
    main()
