#!/usr/bin/env python3
"""Per-scheduled-workflow review: log, run status, code, cache, skip, long-run.

For EVERY scheduled workflow in INDEX.json writes a review record with the
evidence actually held, and a next action. Mechanical, no API calls.

Outputs:
  WORKFLOWS/<slug>/triage/SCHEDULED-REVIEW-2026-12-09.md   (one per workflow)
  reports/scheduled-review-2026-12-09.md                   (grouped summary)
  reports/scheduled-review-2026-12-09.json                 (machine)
  TODO_SCHEDULED_2026-12-09.md                             (one checkbox per workflow)
"""
import gzip, json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
WF = CORPUS / "WORKFLOWS"
RUNS = CORPUS / "runs"
SWEEP = CORPUS / "reports" / "schedule-sweep-2026-12-09.json"
DEFECTS = CORPUS / "reports" / "static-defects-2026-12-09.json"
LONGRUN = CORPUS / "reports" / "long-run-scheduled-2026-12-09.json"
REPORT_MD = CORPUS / "reports" / "scheduled-review-2026-12-09.md"
REPORT_JSON = CORPUS / "reports" / "scheduled-review-2026-12-09.json"
TODO = ROOT.parent / "TODO_SCHEDULED_2026-12-09.md"

RESIDUE = (".disabled", ".draft", ".retired")


def load(p, key=None):
    if not p.is_file():
        return {}
    d = json.loads(p.read_text(encoding="utf-8"))
    return d[key] if key else d


def main():
    idx = load(CORPUS / "INDEX.json")
    wfs = idx["workflows"]
    sweep = {x["slug"]: x for x in load(SWEEP, "workflows")}
    defects = {x["slug"]: [f["code"] for f in x["flags"]] for x in load(DEFECTS, "findings")}
    longrun = {x["slug"]: x for x in load(LONGRUN, "workflows")}
    logman = load(ROOT / "data" / "log-manifest.json").get("bySlug", {})

    rows = []
    for w in wfs:
        slug = w["slug"]
        if (w.get("event_type") != "schedule") and not (w.get("crons") or 0):
            continue
        yml = WF / slug / "latest" / "workflow.yml"
        text = yml.read_text(encoding="utf-8", errors="ignore") if yml.is_file() else ""
        lr = w.get("last_completed_run") or {}
        sw = sweep.get(slug, {})
        codes = defects.get(slug, [])
        lg = longrun.get(slug, {})
        residue = (w.get("file") or "").endswith(RESIDUE)
        has_yaml = yml.is_file()
        run_dir = RUNS / slug
        log_files = sum(1 for _ in run_dir.rglob("*.log.gz")) if run_dir.is_dir() else 0
        has_log = log_files > 0
        concl = (lr.get("conclusion") or "never").lower()
        sev = sw.get("severity") or "NOT_SWEPT"

        flags = []
        if not has_yaml:
            flags.append("NO_YAML")
        if not has_log:
            flags.append("NO_LOG")
        if concl in ("failure", "timed_out", "startup_failure"):
            flags.append("RUN_RED")
        elif concl == "skipped":
            flags.append("RUN_SKIPPED")
        elif concl == "cancelled":
            flags.append("RUN_CANCELLED")
        elif concl == "never" or not lr.get("id"):
            flags.append("NO_RUN")
        if sev in ("FAIL", "SUSPECT", "CONDITION"):
            flags.append("LOG_" + sev)
        if "PIP_NO_CACHE" in codes:
            flags.append("NO_PIP_CACHE")
        if "CANCEL_CASCADE" in codes:
            flags.append("CANCEL_CASCADE")
        if "CONTINUE_ON_ERROR" in codes:
            flags.append("MASKED_STEPS")
        if "NO_TIMEOUT" in codes:
            flags.append("NO_TIMEOUT")
        if (lg.get("max_job_seconds") or 0) >= 1800 or (w.get("cost") or {}).get("avg_minutes_per_run", 0) >= 30:
            flags.append("LONG_RUN")
        if residue:
            flags.append("RESIDUE")

        # next action: one line, most severe first
        if residue:
            action = "LEAVE - residue file (.disabled/.draft/.retired); no runtime cost"
        elif not has_yaml:
            action = "COLLECT YAML - cannot review code"
        elif concl in ("failure", "timed_out", "startup_failure"):
            action = "FIX - latest run red; read cited log line, fix, validate"
        elif sev == "FAIL":
            action = "FIX - traceback/import error in retained log"
        elif "SILENT_FAILURE" == w.get("verdict") or "MASKED_STEPS" in flags:
            action = "REVIEW - masked steps (continue-on-error); surface the real failure"
        elif sev == "SUSPECT":
            action = "INSPECT - failed step / 404 / DB error in log"
        elif not has_log:
            action = "RE-RUN - no log retained (expired or never collected)"
        elif concl == "skipped":
            action = "CHECK - scheduled run skipped; confirm the if: guard is intended"
        elif (w.get("cost") or {}).get("avg_minutes_per_run", 0) >= 30:
            action = "OPTIMIZE - long average runtime; cache/split/cap"
        elif sev == "CONDITION":
            action = "MONITOR - rate-limit/auth/timeout only"
        elif "PIP_NO_CACHE" in codes:
            action = "CACHE - add pip cache"
        else:
            action = "OK - no action in window"

        rows.append({
            "slug": slug, "file": w.get("file"), "event_type": w.get("event_type"),
            "quadrant": w.get("priority_quadrant"), "verdict": w.get("verdict"),
            "runs": (w.get("cost") or {}).get("runs"),
            "failure_pct": (w.get("cost") or {}).get("failure_pct"),
            "avg_minutes": (w.get("cost") or {}).get("avg_minutes_per_run"),
            "last_run": lr.get("id"), "last_at": lr.get("at"), "last_branch": lr.get("branch"),
            "conclusion": concl,
            "has_yaml": has_yaml, "has_log": has_log,
            "logs": log_files,
            "sweep_severity": sev,
            "signatures": sw.get("hits") or {},
            "max_job_min": round((lg.get("max_job_seconds") or 0) / 60, 1),
            "defect_codes": codes,
            "flags": flags,
            "action": action,
        })

    order = ["FIX", "REVIEW", "INSPECT", "COLLECT", "RE-RUN", "CHECK", "OPTIMIZE", "CACHE", "MONITOR", "LEAVE", "OK"]
    def bucket(a):
        for i, o in enumerate(order):
            if a.startswith(o):
                return i
        return len(order)
    rows.sort(key=lambda r: (bucket(r["action"]), -(r["runs"] or 0)))

    # per-workflow records
    for r in rows:
        d = WF / r["slug"] / "triage"
        d.mkdir(parents=True, exist_ok=True)
        sig = ", ".join(f"{k}:{v}" for k, v in sorted(r["signatures"].items(), key=lambda kv: -kv[1])[:5]) or "-"
        (d / "SCHEDULED-REVIEW-2026-12-09.md").write_text(
            f"""# Scheduled review - {r['slug']}

- **Event:** {r['event_type']} · **Quadrant:** {r['quadrant']} · **Verdict:** `{r['verdict']}`
- **Runs / fail% / avg:** {r['runs']} / {r['failure_pct']} / {r['avg_minutes']} min
- **Last run:** {r['last_run'] or 'never'} · {r['last_at'] or '-'} · branch `{r['last_branch'] or '-'}` · conclusion `{r['conclusion']}`
- **Code (workflow.yml):** {'held' if r['has_yaml'] else 'MISSING'}
- **Logs held:** {r['logs']} · **sweep severity:** {r['sweep_severity']}
- **Top signatures:** {sig}
- **Longest measured job:** {r['max_job_min']} min
- **Static defect codes:** {', '.join(r['defect_codes']) or '-'}
- **Flags:** {', '.join(r['flags']) or '-'}

## Next action
**{r['action']}**
""", encoding="utf-8")

    # summary
    by_action = Counter(r["action"].split(" - ")[0] for r in rows)
    by_sev = Counter(r["sweep_severity"] for r in rows)
    L = ["# Scheduled workflow review - 2026-12-09", "",
         f"All **{len(rows)}** scheduled workflows reviewed mechanically: log presence, run status, "
         "code presence, cache, skip, long-run and static defects. One record per workflow in "
         "`WORKFLOWS/<slug>/triage/SCHEDULED-REVIEW-2026-12-09.md`.", "",
         "This is a **mechanical review**: it confirms what evidence exists and what to do next. "
         "It is not a verdict that a workflow works.", "",
         "Notes on counts: `INDEX.json` has two scheduled numbers - `counts.scheduled` **341** "
         "(by *category*) and `event_types.schedule` **348** (by *event type*). They are different "
         "taxonomies, not a contradiction; this review uses **348**. 'Logs held' is the actual "
         "`*.log.gz` count on disk, not the older log manifest.", "",
         "## Actions", "", "| Action | Count |", "|---|---|"]
    for k, v in by_action.most_common():
        L.append(f"| {k} | {v} |")
    L += ["", "## Sweep severity", "", "| Severity | Count |", "|---|---|"]
    for k, v in by_sev.most_common():
        L.append(f"| {k} | {v} |")
    L += ["", "## Evidence coverage", "",
          f"- With workflow YAML: **{sum(1 for r in rows if r['has_yaml'])}/{len(rows)}**",
          f"- With at least one log: **{sum(1 for r in rows if r['has_log'])}/{len(rows)}**",
          f"- With a completed run: **{sum(1 for r in rows if r['last_run'] and r['conclusion'] not in ('never', 'never in sample', 'skipped', ''))}/{len(rows)}**",
          f"- Long-run (avg >= 30 min or job >= 30 min): **{sum(1 for r in rows if 'LONG_RUN' in r['flags'])}**",
          f"- No pip cache: **{sum(1 for r in rows if 'NO_PIP_CACHE' in r['flags'])}**", ""]
    for name in ["FIX", "REVIEW", "INSPECT", "RE-RUN", "CHECK", "COLLECT"]:
        group = [r for r in rows if r["action"].startswith(name)]
        if not group:
            continue
        L += [f"## {name} ({len(group)})", "", "| Workflow | Runs | Fail% | Avg | Last conclusion | Signals |", "|---|---|---|---|---|---|"]
        for r in group:
            sig = ", ".join(f"{k}:{v}" for k, v in sorted(r["signatures"].items(), key=lambda kv: -kv[1])[:3]) or "-"
            L.append(f"| `{r['slug']}` | {r['runs']} | {r['failure_pct']} | {r['avg_minutes']} | {r['conclusion']} | {sig} |")
        L.append("")
    REPORT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    REPORT_JSON.write_text(json.dumps({"generated_at": "2026-12-09", "method": "mechanical per-scheduled-workflow review; no API",
                                       "total": len(rows), "by_action": dict(by_action), "workflows": rows}, indent=1),
                           encoding="utf-8")

    T = ["# TODO - scheduled workflows (one per workflow, 2026-12-09)", "",
         f"Generated from the scheduled review of **{len(rows)}** workflows. `[x]` = no action needed in window.",
         "Each line links to its record in `GHACTIONS/eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/<slug>/triage/`.", ""]
    for r in rows:
        box = "x" if r["action"].startswith(("OK", "LEAVE")) else " "
        T.append(f"- [{box}] **{r['slug']}** - {r['action']} (runs {r['runs']}, fail {r['failure_pct']}%, last `{r['conclusion']}`)")
    TODO.write_text("\n".join(T) + "\n", encoding="utf-8")

    print(json.dumps({"scheduled": len(rows), "by_action": dict(by_action),
                      "report": str(REPORT_MD), "todo": str(TODO)}))


if __name__ == "__main__":
    main()
