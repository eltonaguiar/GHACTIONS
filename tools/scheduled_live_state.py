#!/usr/bin/env python3
"""Latest live state for every scheduled workflow, using BATCHED runs pages.

Instead of one API call per workflow (348 calls), fetch the repo's scheduled
runs 100 at a time and keep the first (latest) run per workflow path. Usually
~10-25 calls in total.

Writes:
  reports/scheduled-live-state-2026-12-09.md
  reports/scheduled-live-state-2026-12-09.json
and updates meta.json.last_completed_run for workflows whose latest main run changed.
"""
import json, subprocess, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
WF = CORPUS / "WORKFLOWS"
OUT_MD = CORPUS / "reports" / "scheduled-live-state-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "scheduled-live-state-2026-12-09.json"
REPO = "eltonaguiar/findtorontoevents_antigravity.ca"
MAX_PAGES = 30


def gh(*a):
    r = subprocess.run(["gh", "api", *a], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[:300])
    return r.stdout


def main():
    idx = json.loads((CORPUS / "INDEX.json").read_text(encoding="utf-8"))
    corpus = {w["path"]: w for w in idx["workflows"]
              if (w.get("event_type") == "schedule") or (w.get("crons") or 0) > 0}

    latest_main, latest_any, in_progress = {}, {}, {}
    pages = 0
    for page in range(1, MAX_PAGES + 1):
        data = json.loads(gh(f"repos/{REPO}/actions/runs?event=schedule&per_page=100&page={page}"))
        runs = data.get("workflow_runs") or []
        pages = page
        if not runs:
            break
        for r in runs:
            path = r.get("path")
            if not path:
                continue
            rec = {"id": r["id"], "conclusion": r.get("conclusion"),
                   "status": r.get("status"), "at": r.get("updated_at"),
                   "branch": r.get("head_branch"), "run_number": r.get("run_number"),
                   "name": r.get("name")}
            if path not in latest_any:
                latest_any[path] = rec
            if r.get("head_branch") == "main" and path not in latest_main:
                latest_main[path] = rec
            if r.get("status") != "completed" and r.get("head_branch") == "main":
                in_progress.setdefault(path, []).append(rec)
        have = sum(1 for p in corpus if p in latest_main)
        if have == len(corpus):
            break

    # Second pass: workflows whose latest run is not schedule-triggered (push /
    # dispatch / workflow_run) never appear in the schedule feed. Read the
    # unfiltered feed 100 at a time until every remaining workflow is matched.
    remaining = {p for p in corpus if p not in latest_main}
    for page in range(1, MAX_PAGES + 1):
        if not remaining:
            break
        data = json.loads(gh(f"repos/{REPO}/actions/runs?per_page=100&page={page}"))
        runs = data.get("workflow_runs") or []
        pages += 1
        if not runs:
            break
        for r in runs:
            path = r.get("path")
            if path in remaining and r.get("head_branch") == "main":
                latest_main[path] = {"id": r["id"], "conclusion": r.get("conclusion"),
                                     "status": r.get("status"), "at": r.get("updated_at"),
                                     "branch": r.get("head_branch"), "run_number": r.get("run_number"),
                                     "name": r.get("name"), "event": r.get("event")}
                remaining.discard(path)

    rows = []
    for path, w in sorted(corpus.items(), key=lambda kv: kv[0]):
        slug = w["slug"]
        lm = latest_main.get(path)
        la = latest_any.get(path)
        old = w.get("last_completed_run") or {}
        changed = bool(lm and lm["id"] != old.get("id"))
        rows.append({
            "slug": slug, "path": path, "live_state": w.get("workflow_state"),
            "old_id": old.get("id"), "old_conclusion": old.get("conclusion"), "old_at": old.get("at"),
            "new_id": lm["id"] if lm else None,
            "new_conclusion": lm["conclusion"] if lm else None,
            "new_at": lm["at"] if lm else None,
            "has_main_run": bool(lm),
            "latest_any_branch": la["branch"] if la else None,
            "latest_any_status": la["status"] if la else None,
            "in_progress": [x["id"] for x in in_progress.get(path, [])],
            "changed": changed,
        })
        if lm and changed:
            mp = WF / slug / "meta.json"
            if mp.is_file():
                m = json.loads(mp.read_text(encoding="utf-8"))
                m["last_completed_run"] = {"id": lm["id"], "conclusion": lm["conclusion"],
                                           "at": lm["at"], "branch": lm["branch"]}
                mp.write_text(json.dumps(m, indent=1), encoding="utf-8")

    concl = Counter(r["new_conclusion"] or "none" for r in rows)
    no_main = [r for r in rows if not r["has_main_run"]]
    out = {"generated_at": "2026-12-09", "pages_fetched": pages,
           "api_calls_approx": pages, "scheduled_corpus": len(corpus),
           "matched_main": len(rows) - len(no_main), "conclusions": dict(concl),
           "in_progress": sum(1 for r in rows if r["in_progress"]),
           "changed_since_corpus": sum(1 for r in rows if r["changed"]), "rows": rows}
    OUT_JSON.write_text(json.dumps(out, indent=1), encoding="utf-8")

    L = ["# Scheduled workflows - latest live state (2026-12-09)", "",
         f"One batched pass: **{pages} API calls** for **{len(corpus)}** scheduled workflows "
         "(runs are fetched 100 at a time, latest run kept per workflow), instead of one call each.",
         "", "| Signal | Count |", "|---|---|",
         f"| Scheduled workflows in corpus | {len(corpus)} |",
         f"| With a main-branch run found | {len(rows)-len(no_main)} |",
         f"| In progress at capture | {sum(1 for r in rows if r['in_progress'])} |",
         f"| Last run changed since corpus | {sum(1 for r in rows if r['changed'])} |",
         "", "## Latest main-branch conclusion", "", "| Conclusion | Count |", "|---|---|"]
    for k, v in concl.most_common():
        L.append(f"| {k} | {v} |")
    bad = [r for r in rows if r["new_conclusion"] in ("failure", "timed_out", "startup_failure", "cancelled")]
    if bad:
        L += ["", f"## Not successful ({len(bad)})", "",
              "| Workflow | Conclusion | Run | At | In progress |", "|---|---|---|---|---|"]
        for r in bad:
            L.append(f"| `{r['slug']}` | {r['new_conclusion']} | {r['new_id']} | {str(r['new_at'])[:16]} | {','.join(map(str,r['in_progress'])) or '-'} |")
    if no_main:
        L += ["", f"## No main-branch run found ({len(no_main)})", "",
              "Expected for several classes, not necessarily a problem:",
              "- `pull_request`-triggered workflows: the run's head branch is the PR branch, never `main`.",
              "- disabled workflows (no runs while disabled) and residue files not registered in Actions.",
              "- workflows whose latest run on `main` is older than the fetched run window.",
              "- `gh-pages`: checked 2026-12-09 - it carries no `.github/workflows` at all, so nothing runs from it.",
              ""]
        L += [f"- `{r['slug']}` (latest on {r['latest_any_branch'] or 'none'})" for r in no_main]
    L += ["", "## TODO", ""]
    for r in rows:
        if r["new_conclusion"] in ("failure", "timed_out", "startup_failure"):
            L.append(f"- [ ] **{r['slug']}** - fix failing run {r['new_id']} ({r['new_conclusion']})")
        elif r["in_progress"]:
            L.append(f"- [ ] **{r['slug']}** - watch in-progress run {','.join(map(str,r['in_progress']))}")
        elif not r["has_main_run"]:
            L.append(f"- [ ] **{r['slug']}** - no main run: confirm enabled/needed")
    L.append("")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"pages": pages, "scheduled": len(corpus), "matched": len(rows)-len(no_main),
                      "conclusions": dict(concl), "changed": sum(1 for r in rows if r["changed"]),
                      "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
