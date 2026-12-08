"""Merge GitHub Actions usage exports into every workflow's meta.json.

Input : _state/usage/<yyyy-mm>/workflow_*.csv  (columns: Workflow, Total minutes,
        Workflow runs, Jobs, Runner type, Runtime OS)
        _state/usage/<yyyy-mm>/workflow_failure_*.csv (Workflow, Has job failures, ...)
Output: meta.json.cost for each WORKFLOWS/<slug>/meta.json, joined by workflow PATH.

The exports are UI-only on this plan (Settings -> Billing -> Actions), so they arrive as
files. They contain no secrets and are committed raw for provenance.

Verdict upgrade: a workflow that is green but burns disproportionate runner time becomes
COST_DEFECT (see DESIGN.md section 11.2) unless it already has a worse verdict.
"""
import argparse, csv, glob, json, os, statistics
from pathlib import Path

COST_DEFECT_AVG_MIN = 30.0      # avg minutes per run
COST_DEFECT_MAX_FAIL = 5.0      # ...while failing less than this
COST_DEFECT_TOTAL_MIN = 2000.0  # or very expensive...
COST_DEFECT_MAX_RUNS = 100      # ...and rarely run
PROTECTED = {"RED", "SILENT_FAILURE", "STALE", "NEVER_RAN", "UNVERIFIABLE"}


def read_csvs(pattern):
    out = []
    for p in sorted(glob.glob(pattern)):
        with open(p, encoding="utf-8-sig", newline="") as fh:
            out.extend(csv.DictReader(fh))
    return out


def num(v):
    try:
        return float(str(v).replace(",", "").strip())
    except Exception:
        return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True,
                    help="corpus folder, e.g. 'eltonaguiar/findtorontoevents_antigravity.ca'")
    ap.add_argument("--usage-dir", required=True, help="folder holding the usage CSVs")
    ap.add_argument("--window", default="", help="label stored as cost.window")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    repo = Path(a.repo_dir)
    # distinguish by COLUMNS, not filename: both exports start with "workflow_"
    minutes, fails = [], []
    for p in sorted(glob.glob(os.path.join(a.usage_dir, "*.csv"))):
        with open(p, encoding="utf-8-sig", newline="") as fh:
            rr = list(csv.DictReader(fh))
        if not rr:
            continue
        cols = set(rr[0].keys())
        if {"Workflow", "Total minutes", "Workflow runs"} <= cols:
            minutes.extend(rr)
        elif {"Workflow", "Has job failures"} <= cols:
            fails.extend(rr)
    if not minutes:
        raise SystemExit(f"no workflow minutes export (Workflow/Total minutes/Workflow runs) under {a.usage_dir}")

    fail_by_path = {}
    for r in fails:
        fail_by_path[r.get("Workflow", "")] = num(r.get("Has job failures"))

    # fleet median for the class-relative rule
    per_run = [num(r["Total minutes"]) / num(r["Workflow runs"])
               for r in minutes if num(r.get("Workflow runs"))]
    median = statistics.median(per_run) if per_run else 0.0

    cost_by_path = {}
    for r in minutes:
        p = r.get("Workflow", "")
        runs = num(r.get("Workflow runs"))
        m = num(r.get("Total minutes"))
        fr = fail_by_path.get(p, 0.0)
        cost_by_path[p] = {
            "window": a.window,
            "minutes": round(m, 1),
            "runs": int(runs),
            "failure_pct": round(fr, 2),
            "avg_minutes_per_run": round(m / runs, 1) if runs else None,
            "wasted_minutes": round(m * fr / 100.0, 1),
            "source": "actions usage export (workflow minutes + failure rate)",
        }

    updated, cost_defects = 0, []
    for meta_path in sorted((repo / "WORKFLOWS").glob("*/meta.json")):
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        c = cost_by_path.get(meta.get("path", ""))
        if not c:
            continue
        meta["cost"] = c
        avg, fr = c["avg_minutes_per_run"] or 0, c["failure_pct"]
        # The 10x-median rule is deliberately class-scoped (DESIGN.md 11.2): a 20-minute
        # data pipeline is a cost to acknowledge, but a 20-minute GUARD is a defect.
        is_policing = any(k in meta["slug"] for k in ("guard", "lint", "health", "check"))
        is_cost_defect = (
            (avg > COST_DEFECT_AVG_MIN and fr < COST_DEFECT_MAX_FAIL)
            or (c["minutes"] > COST_DEFECT_TOTAL_MIN and c["runs"] < COST_DEFECT_MAX_RUNS)
            or (is_policing and median > 0 and avg > 10 * median and fr < COST_DEFECT_MAX_FAIL)
        )
        if is_cost_defect and meta.get("verdict") not in PROTECTED:
            meta["verdict"] = "COST_DEFECT"
            meta["verdict_note"] = (f"green but {avg:.1f} min/run over {c['runs']} runs "
                                    f"({c['minutes']:.0f} min, {fr:.1f}% fail)")
            cost_defects.append((meta["slug"], avg, c["minutes"]))
        if not a.dry_run:
            meta_path.write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")
        updated += 1

    print(f"workflows in export: {len(cost_by_path)}  matched metas: {updated}")
    print(f"fleet median minutes/run: {median:.1f}")
    print(f"COST_DEFECT assigned: {len(cost_defects)}")
    for slug, avg, m in sorted(cost_defects, key=lambda x: -x[2]):
        print(f"  {m:>8,.0f}m  avg {avg:>7.1f}/run  {slug}")


if __name__ == "__main__":
    main()
