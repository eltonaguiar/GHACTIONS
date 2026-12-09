#!/usr/bin/env python3
"""Static defect scan over the corpus: scheduled-first, then everything active.

Reads INDEX.json + WORKFLOWS/*/latest/workflow.yml. No API calls.
Emits reports/static-defects-2026-12-09.{md,json} with per-workflow flags and
a draft fix for each class.
"""
import json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
WF = CORPUS / "WORKFLOWS"
OUT_MD = CORPUS / "reports" / "static-defects-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "static-defects-2026-12-09.json"

CRON = re.compile(r"cron:\s*['\"]([^'\"]+)['\"]")


def cron_hours(expr):
    """Minimum hours between fires, or None for non-time crons."""
    p = expr.split()
    if len(p) != 5:
        return None
    m, h = p[0], p[1]
    if h == "*" and m == "*":
        return 1 / 60
    if h == "*":
        return 1
    # step in hour field
    if h.startswith("*/"):
        try:
            return int(h[2:])
        except Exception:
            return 1
    if "," in h:
        vals = sorted(int(x) for x in h.split(",") if x.isdigit())
        if len(vals) < 2:
            return 24
        gaps = [b - a for a, b in zip(vals, vals[1:])] + [24 - vals[-1] + vals[0]]
        return min(gaps)
    return 24


def main():
    idx = json.loads((CORPUS / "INDEX.json").read_text(encoding="utf-8"))
    wfs = idx["workflows"]
    findings = []
    cron_use = defaultdict(list)

    for w in wfs:
        slug = w["slug"]
        yml = WF / slug / "latest" / "workflow.yml"
        text = yml.read_text(encoding="utf-8", errors="ignore") if yml.is_file() else ""
        lines = text.splitlines()
        c = w.get("cost") or {}
        avg = c.get("avg_minutes_per_run")
        runs = c.get("runs")
        fail = c.get("failure_pct")
        lr = w.get("last_completed_run") or {}
        concl = (lr.get("conclusion") or "").lower()
        scheduled = (w.get("event_type") == "schedule") or (w.get("crons") or 0) > 0
        residue = (w.get("file") or "").endswith((".disabled", ".draft", ".retired"))
        flags = []

        crons = CRON.findall(text)
        for cr in crons:
            cron_use[cr].append(slug)
            h = cron_hours(cr)
            if h and avg and (avg / 60) > h:
                flags.append(("CRON_FASTER_THAN_RUNTIME",
                              f"cron {cr} (~{h:g}h) < avg runtime {avg:g} min"))
        if avg and avg >= 60:
            flags.append(("VERY_LONG_RUN", f"avg {avg:g} min/run over {runs} runs"))

        if scheduled and not residue and concl == "skipped":
            flags.append(("SCHEDULED_SKIPPED", "latest scheduled run was skipped"))
        if scheduled and not residue and concl in ("failure", "timed_out", "startup_failure"):
            flags.append(("SCHEDULED_RED", f"latest run {concl}"))
        if scheduled and not residue and runs is None and not lr.get("id"):
            flags.append(("SCHEDULED_NEVER_RAN", "active schedule but no run in window"))
        if scheduled and (fail or 0) >= 10:
            flags.append(("HIGH_FAIL", f"{fail}% failure"))

        # concurrency: cancel + per-ref group = cancelled-run cascade
        if re.search(r"cancel-in-progress:\s*true", text) and \
           re.search(r"group:.*github\.(ref|workflow)", text):
            flags.append(("CANCEL_CASCADE", "cancel-in-progress: true with per-ref group"))

        # writer without concurrency
        writes = re.search(r"git (push|commit)|safe_push|safe_commit_push", text)
        if writes and "concurrency:" not in text:
            flags.append(("WRITER_NO_CONCURRENCY", "pushes/commits with no concurrency group"))

        # push trigger + writer = push storm risk
        if re.search(r"^on:.*push|^\s+push:", text, re.M) and writes:
            flags.append(("PUSH_TRIGGER_WRITER", "push trigger on a committing workflow"))

        # pip install without cache
        if re.search(r"pip install|pip3 install", text) and \
           not re.search(r"cache:\s*['\"]?pip|actions/cache", text):
            flags.append(("PIP_NO_CACHE", "pip install without pip cache"))

        # no timeout anywhere
        if "timeout-minutes" not in text:
            flags.append(("NO_TIMEOUT", "no timeout-minutes anywhere"))

        # continue-on-error masking
        nce = len(re.findall(r"continue-on-error:\s*true", text))
        if nce:
            flags.append(("CONTINUE_ON_ERROR", f"{nce} continue-on-error: true"))

        # disabled residue
        f = w.get("file") or ""
        if f.endswith((".disabled", ".draft", ".retired")):
            flags.append(("RESIDUE_FILE", f))

        if flags:
            findings.append({"slug": slug, "event_type": w.get("event_type"),
                             "quadrant": w.get("priority_quadrant"), "verdict": w.get("verdict"),
                             "runs": runs, "avg_minutes": avg, "failure_pct": fail,
                             "flags": [{"code": k, "detail": d} for k, d in flags]})

    def rank(x):
        sched = 0 if x["event_type"] == "schedule" else 1
        return (sched, -(x["runs"] or 0))

    findings.sort(key=rank)
    by_code = Counter(f["code"] for x in findings for f in x["flags"])

    out = {
        "schema": "gha-static-defects/v1", "generated_at": "2026-12-09",
        "method": "static scan of corpus YAML + INDEX.json; no API calls",
        "inventory": len(wfs), "flagged": len(findings),
        "by_code": dict(by_code.most_common()),
        "findings": findings,
    }
    OUT_JSON.write_text(json.dumps(out, indent=1), encoding="utf-8")

    FIX = {
        "CRON_FASTER_THAN_RUNTIME": "Widen the cron (or shorten the job). A run that outlives its interval overlaps the next one.",
        "VERY_LONG_RUN": "Split the job, cache dependencies, or cap with timeout-minutes; review per the long-run report.",
        "SCHEDULED_SKIPPED": "A skipped schedule is not a pass. Check `if:` guards and upstream conditions.",
        "SCHEDULED_RED": "Read the failed log, fix the cause, validate with a fresh run.",
        "SCHEDULED_NEVER_RAN": "No run in window: confirm the cron is valid and the workflow is enabled.",
        "HIGH_FAIL": "Fix failures before optimizing runtime; each failed run wastes the full average.",
        "CANCEL_CASCADE": "Use a fixed group name (or cancel only on PR). cancel-in-progress:true + per-ref group cancels the previous run 6s in.",
        "WRITER_NO_CONCURRENCY": "Add a named concurrency group with cancel-in-progress:false so pushes serialize.",
        "PUSH_TRIGGER_WRITER": "Remove the push trigger (cron picks up changes) or add paths filters; push+commit is a cascade.",
        "PIP_NO_CACHE": "Add `cache: 'pip'` to setup-python or actions/cache on ~/.cache/pip with a stable key.",
        "NO_TIMEOUT": "Add job-level timeout-minutes; a hung job holds a runner indefinitely.",
        "CONTINUE_ON_ERROR": "Annotate with ::warning or a `# silent-ok:` comment; the silent-step ratchet counts it.",
        "RESIDUE_FILE": "Disabled/draft/retired file: keep as documentation, or delete the file and the Actions row.",
    }

    L = ["# Static defect scan - 2026-12-09", "",
         f"{len(wfs)} workflows scanned, **{len(findings)} flagged**. Scheduled workflows listed first.",
         "No API calls: this is a static read of the corpus YAML + `INDEX.json`.", "",
         "## Counts by defect", "", "| Code | Count | Draft fix |", "|---|---|---|"]
    for k, v in by_code.most_common():
        L.append(f"| {k} | {v} | {FIX.get(k, '-')} |")

    L += ["", "## Scheduled workflows (priority)", "",
          "| Workflow | Q | Runs | Avg min | Fail% | Flags |", "|---|---|---|---|---|---|"]
    for x in findings:
        if x["event_type"] != "schedule":
            continue
        L.append(f"| `{x['slug']}` | {x['quadrant']} | {x['runs']} | {x['avg_minutes']} | "
                 f"{x['failure_pct']} | {', '.join(f['code'] for f in x['flags'])} |")

    L += ["", "## Non-scheduled / other", "",
          "| Workflow | Event | Runs | Flags |", "|---|---|---|---|"]
    for x in findings:
        if x["event_type"] == "schedule":
            continue
        L.append(f"| `{x['slug']}` | {x['event_type']} | {x['runs']} | {', '.join(f['code'] for f in x['flags'])} |")

    shared = {c: s for c, s in cron_use.items() if len(s) > 1}
    L += ["", "## Shared cron expressions (queue pile-ups)", "",
          "| Cron | Workflows | Slugs |", "|---|---|---|"]
    for c, s in sorted(shared.items(), key=lambda kv: -len(kv[1]))[:15]:
        L.append(f"| `{c}` | {len(s)} | {', '.join(sorted(s)[:6])}{' ...' if len(s) > 6 else ''} |")

    L += ["", "Regenerate: `python tools/static_defect_scan.py`."]
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"flagged": len(findings), "by_code": dict(by_code.most_common(8)),
                      "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
