#!/usr/bin/env python3
"""Scheduled-workflow priority matrix: long-run x cache x skips x failures.

Joins long-run-scheduled JSON with static-defect flags and INDEX metadata.
Emits reports/scheduled-priority-matrix-2026-12-09.md, ordered so the first
row is the most valuable to review next.
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
LONG = CORPUS / "reports" / "long-run-scheduled-2026-12-09.json"
DEFECTS = CORPUS / "reports" / "static-defects-2026-12-09.json"
OUT = CORPUS / "reports" / "scheduled-priority-matrix-2026-12-09.md"

PRIORITY_CODES = {"CANCEL_CASCADE", "PIP_NO_CACHE", "CONTINUE_ON_ERROR", "NO_TIMEOUT",
                  "WRITER_NO_CONCURRENCY", "PUSH_TRIGGER_WRITER", "CRON_FASTER_THAN_RUNTIME"}


def main():
    long_rows = json.loads(LONG.read_text(encoding="utf-8"))["workflows"]
    flags = {f["slug"]: [x["code"] for x in f["flags"]]
             for f in json.loads(DEFECTS.read_text(encoding="utf-8"))["findings"]}

    rows = []
    for r in long_rows:
        codes = [c for c in flags.get(r["slug"], []) if c in PRIORITY_CODES]
        score = 0
        score += 3 if (r["failure_pct"] or 0) >= 10 else 0
        score += 2 if (r["max_job_seconds"] or 0) >= 1800 else 0
        score += 2 if "CANCEL_CASCADE" in codes else 0
        score += 1 if "PIP_NO_CACHE" in codes else 0
        score += 1 if "CONTINUE_ON_ERROR" in codes else 0
        if r.get("conclusion") == "skipped":
            score += 1
        rows.append({**r, "codes": codes, "score": score})

    rows.sort(key=lambda x: (-x["score"], -(x["max_job_seconds"] or 0)))

    L = ["# Scheduled priority matrix - 2026-12-09", "",
         f"{len(rows)} scheduled workflows with avg >= 10 min/run, ordered by defect score",
         "(failure >= 10%: +3; max job >= 30 min: +2; cancel cascade: +2; no pip cache: +1;",
         "silent continue-on-error: +1; latest run skipped: +1).", "",
         "| # | Score | Workflow | Max job min | Avg/run | Fail% | Runs | Codes |",
         "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        L.append(f"| {i} | {r['score']} | `{r['slug']}` | {round((r['max_job_seconds'] or 0)/60,1)} | "
                 f"{r['avg_minutes']} | {r['failure_pct']} | {r['runs']} | {', '.join(r['codes']) or '-'} |")

    n_pip = sum(1 for r in rows if "PIP_NO_CACHE" in r["codes"])
    n_can = sum(1 for r in rows if "CANCEL_CASCADE" in r["codes"])
    n_sil = sum(1 for r in rows if "CONTINUE_ON_ERROR" in r["codes"])
    n_fail = sum(1 for r in rows if (r["failure_pct"] or 0) >= 10)
    L += ["", "## Coverage of the scheduled set", "",
          f"- Long-run scheduled reviewed (avg >= 10 min): **{len(rows)}**",
          f"- With pip cache missing: **{n_pip}**",
          f"- With cancel cascade: **{n_can}**",
          f"- With silent continue-on-error: **{n_sil}**",
          f"- With failure rate >= 10%: **{n_fail}**",
          "",
          "Next: non-scheduled active workflows (recent or frequently run) are covered by",
          "`workflow-audit-2026-12-09.md` (67 active non-scheduled) and `static-defects-2026-12-09.md`."]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"rows": len(rows), "top5": [r["slug"] for r in rows[:5]], "report": str(OUT)}))


if __name__ == "__main__":
    main()
