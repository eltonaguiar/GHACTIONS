#!/usr/bin/env python3
"""Review long-running scheduled workflows using retained log timestamps.

No API. For each scheduled workflow with avg >= 10 min, measures the actual
span of each retained job log, ranks the slowest jobs, and counts cost signals
(sleeps, retries, installs, timeouts). Emits a prioritized report.
"""
import gzip, json, re, statistics
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
INDEX = CORPUS / "INDEX.json"
RUNS = CORPUS / "runs"
OUT_MD = CORPUS / "reports" / "long-run-scheduled-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "long-run-scheduled-2026-12-09.json"

TS = re.compile(r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z)")
COST = {
    "sleep": re.compile(r"\bsleep\s+\d+", re.I),
    "retry": re.compile(r"\bretry|retrying|attempt \d+/\d+", re.I),
    "install": re.compile(r"npm (ci|install)|pip install|apt-get install", re.I),
    "wait": re.compile(r"waiting for|wait for|hold the concurrency", re.I),
    "timeout": re.compile(r"timed? ?out|timeout", re.I),
    "download": re.compile(r"downloading|fetching", re.I),
}


def parse_ts(s):
    s = s.replace("Z", "")
    if "." in s:
        base, frac = s.split(".", 1)
        s = base + "." + frac[:6]  # GitHub logs carry 7 fractional digits; %f takes <=6
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def scan(path):
    first = last = None
    hits = {k: 0 for k in COST}
    lines = 0
    try:
        with gzip.open(path, "rt", errors="ignore") as f:
            for line in f:
                lines += 1
                m = TS.search(line)
                if m:
                    t = parse_ts(m.group(1))
                    if t:
                        if first is None or t < first:
                            first = t
                        if last is None or t > last:
                            last = t
                for k, rx in COST.items():
                    if rx.search(line):
                        hits[k] += 1
    except Exception:
        return None
    dur = (last - first).total_seconds() if first and last else None
    return {"seconds": dur, "lines": lines, "hits": hits}


def main():
    idx = json.loads(INDEX.read_text(encoding="utf-8"))
    rows = []
    for w in idx["workflows"]:
        c = w.get("cost") or {}
        avg = c.get("avg_minutes_per_run") or 0
        sched = (w.get("event_type") == "schedule") or (w.get("crons") or 0) > 0
        if not sched or avg < 10:
            continue
        slug = w["slug"]
        d = RUNS / slug
        jobs = []
        totals = {k: 0 for k in COST}
        if d.is_dir():
            for lg in sorted(d.rglob("*.log.gz")):
                r = scan(lg)
                if not r or r["seconds"] is None:
                    continue
                jobs.append({"log": lg.name, "seconds": round(r["seconds"], 1),
                             "lines": r["lines"]})
                for k, v in r["hits"].items():
                    totals[k] += v
        jobs.sort(key=lambda x: -x["seconds"])
        rows.append({
            "slug": slug, "event_type": w.get("event_type"),
            "quadrant": w.get("priority_quadrant"), "verdict": w.get("verdict"),
            "crons": w.get("crons") or 0,
            "runs": c.get("runs"), "avg_minutes": avg,
            "minutes": c.get("minutes"), "failure_pct": c.get("failure_pct"),
            "branch": (w.get("last_completed_run") or {}).get("branch"),
            "conclusion": (w.get("last_completed_run") or {}).get("conclusion"),
            "log_jobs": len(jobs), "max_job_seconds": jobs[0]["seconds"] if jobs else None,
            "max_job_log": jobs[0]["log"] if jobs else None,
            "sum_log_seconds": round(sum(j["seconds"] for j in jobs), 1) if jobs else 0,
            "cost_signals": totals,
        })

    rows.sort(key=lambda x: (-(x["max_job_seconds"] or 0), -(x["avg_minutes"] or 0)))
    top = rows[:60]
    OUT_JSON.write_text(json.dumps({
        "generated_at": "2026-12-09",
        "method": "log-timestamp span per retained job; no API; cost signals are counts",
        "count": len(rows), "workflows": rows,
    }, indent=1), encoding="utf-8")

    lines = [
        "# Long-running scheduled workflows — 2026-12-09", "",
        f"{len(rows)} scheduled workflows with avg >= 10 min/run. Ranked by the **longest single job log** "
        "(measured from the log's own timestamps), then by average minutes.", "",
        "A long job is not automatically a defect — but every row here is a candidate for a timeout, a split, "
        "a cache, or a concurrency group. `max job` is the slowest retained job; `avg/run` is the usage export.", "",
        "| # | Workflow | Branch | Max job (min) | Avg/run (min) | Total min | Runs | Fail% | Q | Cost signals |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(top, 1):
        sig = ", ".join(f"{k}:{v}" for k, v in r["cost_signals"].items() if v) or "—"
        mx = round((r["max_job_seconds"] or 0) / 60, 1)
        lines.append(f"| {i} | `{r['slug']}` | {r['branch'] or '-'} | **{mx}** | {r['avg_minutes']} | "
                     f"{r['minutes']} | {r['runs']} | {r['failure_pct']} | {r['quadrant']} | {sig} |")
    if len(rows) > len(top):
        lines.append(f"| … | +{len(rows)-len(top)} more in JSON | | | | | | | | |")

    lines += ["", "## Review notes", "",
              "1. **Timeout-less jobs** — any job above 30 min without `timeout-minutes` can occupy a runner indefinitely.",
              "2. **Repeated installs** — `install` counts mean dependency setup runs every job; cache or split.",
              "3. **Sleeps/waits** — `sleep`/`wait` counts are pure cost; they are only acceptable as explicit probes.",
              "4. **Failures on long jobs** — a 74-min job at 27% failure (audit-dashboard) wastes the most minutes.",
              "5. **Split by asset/timeframe** — long scans can be sharded; a split job that fails costs less."]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"scheduled_ge_10min": len(rows), "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
