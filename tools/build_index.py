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

# Workflows whose masked-step fixes were pushed on branch
# fix/gha-masked-high-20261209 (2026-12-09) but have NO fresh validation run yet:
# GitHub API quota/auth was exhausted when validation was attempted, so per the
# "fresh run ID + cited log line + side-effect evidence" bar they must stay
# ACTIVE_WORK until a post-merge run proves the fix. Remove a slug from this set
# only together with recording its last_verified_run_id in meta.json.
FIXED_PENDING_VALIDATION = {
    "smart-money-tracker", "mega-mutation-tracker", "claudes-test-portfolios",
    "genome-daily-pipeline", "growth-stock-screener-daily", "meme-scanner",
    "torontoevent-rapid-validation", "copy-trader-intelligence", "refresh-top-movies",
    "live_spike_trading", "sports-data-snapshots", "value_screener_weekly",
    "deploy-battleground-ftp", "torontoevent-deploy-riseoftheclaw",
}

# A workflow that runs green but burns this much per run is a cost defect, not stable.
COST_ONLY_MIN_AVG_MINUTES = 60.0


def _honest_verdict(repo: Path, meta: dict) -> str:
    """A green run is not a review: without a review file the label is provisional."""
    if meta.get("verdict") != "GREEN_VERIFIED":
        return meta.get("verdict")
    d = repo / "WORKFLOWS" / meta["slug"]
    has = list((d / "latest").glob("REVIEW.md")) or list((d / "reviews").glob("*.md"))
    return "GREEN_VERIFIED" if has else "PROVISIONAL_GREEN"


def compute_final_state(meta: dict, verdict: str):
    """(final_state, last_verified_run_id, feature_disabled_note) for one workflow.

    Final states (owner guidance 2026-12-09): STABLE once a workflow is verified
    and should be skipped unless a new failure/skip appears; ACTIVE_WORK while
    fixes/reviews are outstanding; DISABLED_FEATURE_RESIDUAL only for a confirmed
    delivery-only residual (never on name alone); COST_ONLY for green-but-expensive;
    ONE_OFF_ARCHIVE for residue files. last_verified_run_id is populated only from
    an existing last_completed_run in the corpus - never invented.
    """
    slug = meta.get("slug", "")
    fname = (meta.get("file") or "").rsplit("/", 1)[-1]
    ext = fname.rsplit(".", 1)[1].lower() if "." in fname else ""
    last = meta.get("last_completed_run") or {}
    run_id = last.get("id")
    concl = last.get("conclusion")

    if meta.get("category") == "residue" or ext in ("disabled", "retired", "draft"):
        return ("ONE_OFF_ARCHIVE", None,
                "residue/disabled corpus file (category='residue' or non-yml file state); "
                "not an active workflow")
    if slug in FIXED_PENDING_VALIDATION:
        return ("ACTIVE_WORK", None,
                "masked-step fix pushed on branch fix/gha-masked-high-20261209; fresh "
                "validation run pending (GitHub API quota/auth blocked 2026-12-09) - "
                "do not mark STABLE until a post-merge run + log line + side-effect "
                "evidence are recorded")
    if slug.lower().startswith("discord"):
        return ("ACTIVE_WORK", None,
                "discord-residual-review-pending: confirm the delivery/posting step is "
                "the only part to remove, preserve picks/strategy logic, peer-review "
                "before any disable; never disable on name alone")
    if verdict in ("RED", "SILENT_FAILURE"):
        return ("ACTIVE_WORK", None, meta.get("verdict_note") or f"verdict={verdict}")
    if meta.get("workflow_state", "unknown") != "active":
        return ("ACTIVE_WORK", None,
                f"workflow_state={meta.get('workflow_state', 'unknown')}; "
                "cannot be STABLE while inactive/unmeasured")
    cost = meta.get("cost") or {}
    avg = cost.get("avg_minutes_per_run") or 0
    if verdict in ("GREEN_VERIFIED", "PROVISIONAL_GREEN", "BY_DESIGN") \
            and avg >= COST_ONLY_MIN_AVG_MINUTES and (cost.get("runs") or 0) >= 5:
        return ("COST_ONLY", run_id if concl == "success" else None,
                f"avg {avg:.1f} min/run over {cost.get('runs')} runs "
                f"({cost.get('minutes')} min total) is a cost defect, not a failure "
                f"(verdict={verdict}, last conclusion={concl!r})")
    if verdict == "PROVISIONAL_GREEN":
        return ("ACTIVE_WORK", None,
                "provisional green (no REVIEW.md); needs a review file before STABLE")
    if concl == "success" and verdict in ("GREEN_VERIFIED", "BY_DESIGN"):
        return ("STABLE", run_id, "")
    return ("ACTIVE_WORK", None,
            f"last_completed_run conclusion={concl!r} (verdict={verdict}); not STABLE")


def _final_state_fields(meta: dict, verdict: str):
    """Meta values win when the meta.json carries them; otherwise compute."""
    computed = compute_final_state(meta, verdict)
    return (
        meta.get("final_state") or computed[0],
        meta.get("last_verified_run_id") if "last_verified_run_id" in meta else computed[1],
        meta.get("feature_disabled_note") or computed[2],
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True)
    a = ap.parse_args()
    repo = Path(a.repo_dir)

    metas = []
    # 2026-12-10: with "--repo ." from the corpus root this globbed nothing and still WROTE an empty
    # INDEX.json/INDEX.md at that root - a second, bogus index beside the real one under
    # eltonaguiar/<repo>/. It looked like a no-op (`git status` showed no change to the real index) and the
    # promotions it was supposed to publish never appeared. Refuse instead of writing nothing.
    if not (repo / "WORKFLOWS").is_dir():
        raise SystemExit(f"{repo} has no WORKFLOWS/ directory - pass --repo <owner>/<repo> as stored in the corpus, "
                         f"not the corpus root (a root build writes an empty INDEX.json beside the real one)")

    for p in sorted((repo / "WORKFLOWS").glob("*/meta.json")):
        metas.append(json.loads(p.read_text(encoding="utf-8")))

    rows = []
    for m in metas:
        c = m.get("cost") or {}
        honest = _honest_verdict(repo, m)
        fs, lvr, note = _final_state_fields(m, honest)
        rows.append({
            "slug": m["slug"], "file": m["file"], "path": m.get("path"),
            "category": m.get("category"), "shard": m.get("shard"),
            "triggers": m.get("triggers", []), "crons": m.get("crons", 0),
            "verdict": honest, "claimed_by": m.get("claimed_by"),
            "workflow_state": m.get("workflow_state", "unknown"),
            "event_type": m.get("event_type"), "priority_quadrant": m.get("priority_quadrant"),
            "priority": m.get("priority"),
            "reviewed_at": m.get("reviewed_at"),
            "last_completed_run": m.get("last_completed_run"),
            "final_state": fs,
            "last_verified_run_id": lvr,
            "feature_disabled_note": note,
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
        "final_states": dict(Counter(r["final_state"] for r in rows)),
        "quadrants": dict(Counter((r["priority_quadrant"] or "Q?") for r in rows)),  # None -> "Q?": a null quadrant is unmeasured, not a sortable label
        # (line 186 crashed with TypeError comparing None with str, so the index could not be rebuilt at all)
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
        f"Final states: " + ", ".join(f"{k}={v}" for k, v in sorted(index["final_states"].items()))
        + " - STABLE = verified, skip unless a new failure/skip appears; ACTIVE_WORK = fix/review "
          "outstanding; COST_ONLY = green but >=60 min/run; ONE_OFF_ARCHIVE = residue files; "
          "DISABLED_FEATURE_RESIDUAL = confirmed delivery-only residual (peer-reviewed).",
        "",
        "Quadrants: " + ", ".join(f"{k}={v}" for k, v in sorted(index["quadrants"].items(), key=lambda kv: (kv[0] is None, str(kv[0]))))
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
                  "| verdict | quadrant | event | workflow | shard | minutes | wasted | last run | final state | verified run | claim |",
                  "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in group:
            c = r["cost"] or {}
            mins = f"{c['minutes']:,.0f}" if c.get("minutes") is not None else "-"
            waste = f"{c['wasted_minutes']:,.0f}" if c.get("wasted_minutes") is not None else "-"
            rid = (r["last_completed_run"] or {}).get("id") or "-"
            lines.append(f"| {r['verdict']} | {r.get('priority_quadrant') or 'Q?'} | "
                         f"{r.get('event_type') or '?'} | `{r['slug']}` | {r['shard']} | "
                         f"{mins} | {waste} | {rid} | {r['final_state']} | "
                         f"{r['last_verified_run_id'] or '-'} | {r['claimed_by'] or '-'} |")
        lines.append("")
    (repo / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"index rebuilt: {len(rows)} workflows, verdicts={index['verdicts']}")
    print(f"final_states={index['final_states']}")
    print(f"cost totals: {ct}")


if __name__ == "__main__":
    main()
