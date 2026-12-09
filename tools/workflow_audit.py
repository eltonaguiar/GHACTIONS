#!/usr/bin/env python3
"""Inventory audit: scheduled vs non-scheduled, frequency, finance value, stale/disabled.

Uses corpus INDEX.json + live Actions states (passed via --states json) or a snapshot.
No log scanning here; that is the sweep's job.
"""
import argparse, json, re, subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
OUT_MD = CORPUS / "reports" / "workflow-audit-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "workflow-audit-2026-12-09.json"
REPO = "eltonaguiar/findtorontoevents_antigravity.ca"

FIN = re.compile(r"(crypto|stock|equity|forex|bond|commodity|future|etf|trade|trading|pick|gainer|signal|portfolio|market|momentum|alpha|quant)", re.I)
AUDIT_FEEDS = ["dashboard_data.json", "consensus_output.json", "conviction_picks.json",
               "master_picks_tracker.json", "audit2_forward.json", "audit3_ledger.json"]


def _count_field(f, lo, hi):
    if f == "*":
        return hi - lo + 1
    if f.startswith("*/"):
        try:
            return max(1, (hi - lo + 1) // int(f[2:]))
        except Exception:
            return 1
    n = 0
    for part in f.split(","):
        if "-" in part:
            try:
                a, b = part.split("-")[:2]
                n += int(b) - int(a) + 1
            except Exception:
                n += 1
        else:
            n += 1
    return max(1, n)


def fires_per_day(cron):
    p = cron.split()
    if len(p) != 5:
        return None
    minute, hour, dom, mon, dow = p
    per_day = _count_field(minute, 0, 59) * _count_field(hour, 0, 23)
    if dow != "*":
        per_day *= _count_field(dow, 0, 6) / 7.0
    elif dom != "*":
        per_day *= min(1.0, _count_field(dom, 1, 31) / 30.0)
    if mon != "*":
        per_day *= min(1.0, _count_field(mon, 1, 12) / 12.0)
    return round(per_day, 2)


def live_states():
    out = subprocess.run(["gh", "api", f"repos/{REPO}/actions/workflows?per_page=100",
                          "--paginate", "--slurp"], capture_output=True, text=True)
    pages = json.loads(out.stdout)
    rows = [w for p in pages for w in p.get("workflows", [])]
    return {w["path"]: w["state"] for w in rows}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--states", help="json file: [{path,state}]")
    a = ap.parse_args()
    if a.states:
        rows = json.loads(Path(a.states).read_text(encoding="utf-8"))
        states = {r["path"]: r["state"] for r in rows}
    else:
        states = live_states()

    idx = json.loads((CORPUS / "INDEX.json").read_text(encoding="utf-8"))
    wfs = idx["workflows"]

    records = []
    for w in wfs:
        path = w.get("path") or ""
        slug = w["slug"]
        c = w.get("cost") or {}
        text = ""
        yml = CORPUS / "WORKFLOWS" / slug / "latest" / "workflow.yml"
        if yml.is_file():
            text = yml.read_text(encoding="utf-8", errors="ignore")
        crons = re.findall(r"cron:\s*['\"]([^'\"]+)['\"]", text)
        fin_refs = [f for f in AUDIT_FEEDS if f in text]
        records.append({
            "slug": slug, "path": path,
            "event_type": w.get("event_type"),
            "category": w.get("category"),
            "crons": crons,
            "live_state": states.get(path, "not_in_actions"),
            "runs": c.get("runs"), "minutes": c.get("minutes"),
            "avg_minutes": c.get("avg_minutes_per_run"),
            "failure_pct": c.get("failure_pct"),
            "quadrant": w.get("priority_quadrant"),
            "verdict": w.get("verdict"),
            "last_at": (w.get("last_completed_run") or {}).get("at"),
            "last_branch": (w.get("last_completed_run") or {}).get("branch"),
            "last_conclusion": (w.get("last_completed_run") or {}).get("conclusion"),
            "financial": bool(FIN.search(slug) or FIN.search(path)),
            "audit_refs": fin_refs,
            "one_off": (c.get("runs") or 0) <= 1,
        })

    active = [r for r in records if r["live_state"] == "active"]
    non_sched = [r for r in active if r["event_type"] != "schedule"]
    single = [r for r in active if r["one_off"]]
    fin = [r for r in records if r["financial"] or r["audit_refs"]]
    feeds = [r for r in records if r["audit_refs"]]

    top_runs = sorted([r for r in active if r["runs"]], key=lambda x: -x["runs"])[:25]
    top_min = sorted([r for r in active if r["minutes"]], key=lambda x: -x["minutes"])[:25]

    freq = []
    for r in records:
        for cron in r["crons"]:
            f = fires_per_day(cron)
            if f:
                freq.append({"slug": r["slug"], "cron": cron, "per_day": f,
                             "runs": r["runs"], "minutes": r["minutes"], "state": r["live_state"]})
    freq.sort(key=lambda x: -x["per_day"])
    out_freq = freq[:40]

    out = {
        "generated_at": "2026-12-09",
        "counts": {
            "total": len(records),
            "live_active": len(active),
            "live_disabled": sum(1 for r in records if r["live_state"] == "disabled_manually"),
            "not_in_actions": sum(1 for r in records if r["live_state"] == "not_in_actions"),
            "non_scheduled_active": len(non_sched),
            "single_run_active": len(single),
            "financial": len(fin),
            "audit_feed_producers": len(feeds),
        },
        "by_event": dict(Counter(r["event_type"] for r in records)),
        "non_scheduled": non_sched,
        "single_run": single,
        "financial": fin,
        "top_runs": top_runs,
        "top_minutes": top_min,
        "frequency": out_freq,
        "records": records,
    }
    OUT_JSON.write_text(json.dumps(out, indent=1), encoding="utf-8")

    L = ["# Workflow inventory audit — 2026-12-09", "",
         "Answers: what is active, what is non-scheduled, what is a one-off, what is financial,",
         "what feeds the audit pages, and what is expensive/frequent.", ""]
    c = out["counts"]
    L += ["## Counts", "", "| Metric | Value |", "|---|---|"]
    for k, v in c.items():
        L.append(f"| {k.replace('_',' ')} | {v} |")
    L += ["", "## Event types (corpus)", "", "| Event | Count |", "|---|---|"]
    for k, v in sorted(out["by_event"].items(), key=lambda x: -x[1]):
        L.append(f"| {k or 'unknown'} | {v} |")

    L += ["", f"## Active non-scheduled workflows ({len(non_sched)})", "",
          "| Workflow | Event | Runs | Last run | Branch | Conclusion | One-off? |",
          "|---|---|---|---|---|---|---|"]
    for r in sorted(non_sched, key=lambda x: -(x["runs"] or 0))[:60]:
        L.append(f"| `{r['slug']}` | {r['event_type']} | {r['runs']} | {(r['last_at'] or '')[:10]} | "
                 f"{r['last_branch'] or '-'} | {r['last_conclusion'] or '-'} | {'yes' if r['one_off'] else 'no'} |")

    L += ["", f"## Single-run active workflows ({len(single)})", "",
          "Likely one-off fixes or manual probes. Zero cost while disabled; review only if re-enabled.", ""]
    L += [f"- `{r['slug']}` — {r['event_type']}, {r['runs']} run(s), last {r['last_at']}"
          for r in sorted(single, key=lambda x: x["slug"])]

    L += ["", f"## Financial / audit-feeding workflows ({len(fin)})", "",
          "| Workflow | Feeds | Runs | Minutes | Fail% | Live |", "|---|---|---|---|---|---|"]
    for r in sorted(fin, key=lambda x: -(x["minutes"] or 0))[:50]:
        L.append(f"| `{r['slug']}` | {', '.join(r['audit_refs']) or '—'} | {r['runs']} | "
                 f"{r['minutes']} | {r['failure_pct']} | {r['live_state']} |")

    L += ["", "## Cron fire rate (computed from the expression)", "",
          "| Fires/day | Workflow | Cron | Runs | Minutes | State |", "|---|---|---|---|---|---|"]
    for f in out_freq[:30]:
        L.append(f"| {f['per_day']} | `{f['slug']}` | `{f['cron']}` | {f['runs']} | {f['minutes']} | {f['state']} |")
    L += ["", "## Most frequent (by runs)", "", "| Workflow | Runs | Minutes | Avg | Event |", "|---|---|---|---|---|"]
    for r in top_runs:
        L.append(f"| `{r['slug']}` | {r['runs']} | {r['minutes']} | {r['avg_minutes']} | {r['event_type']} |")
    L += ["", "## Most expensive (by minutes)", "", "| Workflow | Minutes | Runs | Avg | Event |", "|---|---|---|---|---|"]
    for r in top_min:
        L.append(f"| `{r['slug']}` | {r['minutes']} | {r['runs']} | {r['avg_minutes']} | {r['event_type']} |")

    L += ["", "## Rules applied", "",
          "- **Disabled non-scheduled**: no runtime cost; keep disabled unless it is the only path to a needed artefact.",
          "- **Branch-only (dark)**: green there does not describe `main`; merge or delete, do not count as main health.",
          "- **Open PRs**: `pull_request` workflows run on the PR head; they need review/merge, not a push to main.",
          "- **Financial**: value is only real if the output is consumed (audit feed) and the picks survive forward testing.",
          "- **Frequency**: reduce when runs >> downstream change rate (e.g. hourly producer feeding a 3-hourly page)."]
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"counts": c, "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
