#!/usr/bin/env python3
"""Write long-run review notes per workflow from measured job spans."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
DATA = CORPUS / "reports" / "long-run-scheduled-2026-12-09.json"
OUT = CORPUS / "reports" / "long-run-review-2026-12-09.md"

def recs(r):
    s = r["cost_signals"]
    out = []
    if (r["max_job_seconds"] or 0) > 1800:
        out.append(f"Single job runs **{round(r['max_job_seconds']/60,1)} min** — shard it or cap it with `timeout-minutes`.")
    if s.get("timeout", 0) >= 50:
        out.append(f"{s['timeout']} timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.")
    if s.get("install", 0) >= 20:
        out.append(f"{s['install']} install lines — cache dependencies (`actions/cache`, lockfile key).")
    if s.get("sleep", 0) > 0:
        out.append(f"{s['sleep']} sleep lines — replace fixed sleeps with a readiness poll.")
    if s.get("download", 0) >= 200:
        out.append(f"{s['download']} downloads — batch requests; cache responses for the run.")
    if (r["failure_pct"] or 0) >= 10:
        out.append(f"**{r['failure_pct']}% failure** on a long job — fix failures before optimizing runtime; each failed run wastes {round((r['avg_minutes'] or 0),1)} min.")
    if not out:
        out.append("No cost signal stands out; keep monitoring.")
    return out

def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    top = d["workflows"][:12]
    lines = ["# Long-run review — top 12 — 2026-12-09", "",
             "Measured from retained log timestamps. Recommendations are mechanical; each needs",
             "a validation run after the change.", ""]
    for r in top:
        slug = r["slug"]
        yml = CORPUS / "WORKFLOWS" / slug / "latest" / "workflow.yml"
        has_timeout = "timeout-minutes" in yml.read_text(encoding="utf-8", errors="ignore") if yml.is_file() else None
        lines += [f"## `{slug}`", "",
                  f"- max job **{round((r['max_job_seconds'] or 0)/60,1)} min** · avg/run {r['avg_minutes']} · total {r['minutes']} min · runs {r['runs']} · fail {r['failure_pct']}%",
                  f"- branch `{r['branch']}` · quadrant {r['quadrant']} · `timeout-minutes` in YAML: **{has_timeout}**",
                  ""]
        lines += [f"- {x}" for x in recs(r)]
        lines.append("")
        # per-workflow note
        rv = CORPUS / "WORKFLOWS" / slug / "reviews"
        rv.mkdir(parents=True, exist_ok=True)
        (rv / "REVIEW-LONGRUN-2026-12-09.md").write_text(
            f"# Long-run review — {slug}\n\n"
            f"- Max job: {round((r['max_job_seconds'] or 0)/60,1)} min\n"
            f"- Avg/run: {r['avg_minutes']} min · total {r['minutes']} min · runs {r['runs']} · fail {r['failure_pct']}%\n"
            f"- `timeout-minutes` present: {has_timeout}\n\n## Recommendations\n" +
            "\n".join(f"- {x}" for x in recs(r)) + "\n", encoding="utf-8")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"reviewed": len(top), "report": str(OUT)}))

if __name__ == "__main__":
    main()
