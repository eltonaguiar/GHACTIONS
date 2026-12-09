#!/usr/bin/env python3
"""Mechanical schedule sweep: scan retained logs for failure signatures.

No GitHub API. Reads INDEX.json + runs/<slug>/*.log.gz. Emits counts only
(no raw log lines) so nothing secret can leak into the public corpus.
"""
import gzip, json, re, sys
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
INDEX = CORPUS / "INDEX.json"
RUNS = CORPUS / "runs"
OUT_MD = CORPUS / "reports" / "schedule-sweep-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "schedule-sweep-2026-12-09.json"
SITE_JSON = ROOT / "data" / "schedule-sweep.json"

PATTERNS = {
    "traceback": re.compile(r"Traceback \(most recent call last\)", re.I),
    "module_not_found": re.compile(r"(ModuleNotFoundError|ImportError: cannot import)", re.I),
    "file_not_found": re.compile(r"(FileNotFoundError|No such file or directory)", re.I),
    "http_404": re.compile(r"(?i)(\bHTTP[^\n]{0,12}\b404\b|\bstatus(?:[_ ]?code)?\s*[=:]\s*404\b|Client Error: 404|404 Not Found|Not Found \(404\)|\b404\b[^\n]{0,20}\bNot Found\b)"),
    "http_401_403": re.compile(r"(?i)(\bHTTP[^\n]{0,12}\b(?:401|403)\b|\bstatus(?:[_ ]?code)?\s*[=:]\s*(?:401|403)\b|Client Error: (?:401|403)|Unauthorized|Forbidden)"),
    "rate_limited": re.compile(r"rate.?limit|429 Too Many", re.I),
    "timeout": re.compile(r"(timed? ?out|TimeoutError)", re.I),
    "db_error": re.compile(r"(OperationalError|Access denied for user|Lost connection to MySQL)", re.I),
    "permission": re.compile(r"Permission denied", re.I),
    "failed_step": re.compile(r"##\[error\]|Process completed with exit code [1-9]", re.I),
}
# lines that look like a secret; never emit them, but count
SECRETISH = re.compile(r"(token|password|passwd|secret|api[_-]?key|bearer)\s*[=:]", re.I)


def scan(path):
    hits = Counter()
    try:
        with gzip.open(path, "rt", errors="ignore") as f:
            for line in f:
                for name, rx in PATTERNS.items():
                    if rx.search(line):
                        hits[name] += 1
    except Exception as e:
        hits["scan_error"] += 1
    return hits


def main():
    idx = json.loads(INDEX.read_text(encoding="utf-8"))
    wfs = idx["workflows"]
    by_slug = {w["slug"]: w for w in wfs}

    def is_recurring(w):
        return (w.get("event_type") == "schedule") or (w.get("crons") or 0) > 0

    def runs(w):
        return (w.get("cost") or {}).get("runs") or 0

    def avg_min(w):
        return (w.get("cost") or {}).get("avg_minutes_per_run") or 0

    def total_min(w):
        return (w.get("cost") or {}).get("minutes") or 0

    schedule_only = [w for w in wfs if w.get("event_type") == "schedule"]
    recurring = [w for w in wfs if is_recurring(w)]
    high_run = [w for w in wfs if runs(w) >= 50]
    long_run = [w for w in wfs if avg_min(w) >= 30]          # a single run ties a runner 30+ min
    heavy = [w for w in wfs if total_min(w) >= 1000]          # >16h of runner time in the window
    targets = {w["slug"]: w for w in recurring + high_run + long_run + heavy}

    results = []
    for slug, w in targets.items():
        d = RUNS / slug
        logs = sorted(d.rglob("*.log.gz")) if d.is_dir() else []
        hits = Counter()
        for lg in logs:
            hits.update(scan(lg))
        r = runs(w)
        fail = (w.get("cost") or {}).get("failure_pct")
        # severity: strongest failure evidence present
        if hits.get("traceback") or hits.get("module_not_found"):
            sev = "FAIL"
        elif hits.get("failed_step") or hits.get("http_404") or hits.get("db_error"):
            sev = "SUSPECT"
        elif hits.get("rate_limited") or hits.get("timeout") or hits.get("permission") or hits.get("http_401_403"):
            sev = "CONDITION"
        elif logs:
            sev = "CLEAN_IN_WINDOW"
        else:
            sev = "UNVERIFIED"
        c = w.get("cost") or {}
        results.append({
            "slug": slug,
            "event_type": w.get("event_type"),
            "crons": w.get("crons") or 0,
            "quadrant": w.get("priority_quadrant"),
            "verdict": w.get("verdict"),
            "runs": r,
            "failure_pct": fail,
            "minutes": c.get("minutes"),
            "avg_minutes": c.get("avg_minutes_per_run"),
            "wasted_minutes": c.get("wasted_minutes"),
            "logs": len(logs),
            "severity": sev,
            "long_run": (avg_min(w) >= 30),
            "heavy": (total_min(w) >= 1000),
            "hits": dict(hits),
        })

    order = {"FAIL": 0, "SUSPECT": 1, "CONDITION": 2, "CLEAN_IN_WINDOW": 3, "UNVERIFIED": 4}
    results.sort(key=lambda x: (order[x["severity"]], -(x["runs"] or 0), x["slug"]))

    summary = Counter(x["severity"] for x in results)
    hit_totals = Counter()
    for x in results:
        for k, v in x["hits"].items():
            hit_totals[k] += v

    out = {
        "schema": "gha-schedule-sweep/v1",
        "generated_at": "2026-12-09",
        "method": "mechanical gzip log scan for failure signatures; counts only, no raw lines; no GitHub API",
        "inventory": {
            "workflows_total": len(wfs),
            "schedule_event": len(schedule_only),
            "recurring_crons": len(recurring),
            "high_run_ge_50": len(high_run),
            "long_run_avg_ge_30min": len(long_run),
            "heavy_ge_1000min": len(heavy),
            "swept": len(targets),
        },
        "severity": dict(summary),
        "signature_totals": dict(hit_totals.most_common()),
        "workflows": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=1), encoding="utf-8")
    SITE_JSON.parent.mkdir(parents=True, exist_ok=True)
    SITE_JSON.write_text(json.dumps(out, indent=None), encoding="utf-8")

    # markdown report
    lines = [
        "# Schedule sweep — mechanical log scan (2026-12-09)",
        "",
        f"Scope: {out['inventory']['schedule_event']} schedule-event workflows, "
        f"{out['inventory']['recurring_crons']} recurring (crons>0), "
        f"{out['inventory']['high_run_ge_50']} high-run (>=50), "
        f"{out['inventory']['long_run_avg_ge_30min']} long-run (avg >=30 min/run), "
        f"{out['inventory']['heavy_ge_1000min']} heavy (>=1000 min total). "
        f"Swept union: {out['inventory']['swept']}.",
        "",
        "Method: scan retained gzip logs for failure signatures. **Counts only** — no raw log lines "
        "are published. No GitHub API calls. A clean scan is *not* a review; it means no signature "
        "matched inside the logs we hold.",
        "",
        "## Severity",
        "",
        "| Severity | Count | Meaning |",
        "|---|---|---|",
    ]
    meaning = {
        "FAIL": "Traceback / import error in log",
        "SUSPECT": "failed step, 404 or DB error",
        "CONDITION": "rate-limit / auth / timeout / permission",
        "CLEAN_IN_WINDOW": "no signature matched in held logs",
        "UNVERIFIED": "no log retained",
    }
    for k in ["FAIL", "SUSPECT", "CONDITION", "CLEAN_IN_WINDOW", "UNVERIFIED"]:
        lines.append(f"| {k} | {summary.get(k,0)} | {meaning[k]} |")
    lines += ["", "## Signature totals", "", "| Signature | Hits |", "|---|---|"]
    for k, v in hit_totals.most_common():
        lines.append(f"| {k} | {v} |")

    lines += ["", "## Priority worklist (FAIL/SUSPECT first, then by runs)", "",
              "| Severity | Workflow | Event | Q | Runs | Fail% | Logs | Top signatures |",
              "|---|---|---|---|---|---|---|---|"]
    for x in results[:120]:
        tops = ", ".join(f"{k}:{v}" for k, v in Counter(x["hits"]).most_common(3)) or "—"
        lines.append(f"| {x['severity']} | `{x['slug']}` | {x['event_type']} | {x['quadrant']} | "
                     f"{x['runs']} | {x['failure_pct']} | {x['logs']} | {tops} |")
    if len(results) > 120:
        lines.append(f"| … | +{len(results)-120} more in JSON | | | | | | |")

    long_sorted = sorted([x for x in results if x["long_run"]],
                         key=lambda x: -(x["avg_minutes"] or 0))
    lines += ["", "## Long-running / heavy workflows (cost risk, green or not)", "",
              "| Avg min/run | Total min | Wasted | Runs | Workflow | Event | Severity |",
              "|---|---|---|---|---|---|---|"]
    for x in long_sorted[:60]:
        lines.append(f"| {x['avg_minutes']} | {x['minutes']} | {x['wasted_minutes']} | {x['runs']} | "
                     f"`{x['slug']}` | {x['event_type']} | {x['severity']} |")
    if len(long_sorted) > 60:
        lines.append(f"| … | | | | +{len(long_sorted)-60} more in JSON | | |")

    lines += ["", "Regenerate: `python tools/sweep_schedule.py`."]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"severity": dict(summary), "swept": len(targets),
                      "json": str(OUT_JSON), "md": str(OUT_MD)}))


if __name__ == "__main__":
    main()
