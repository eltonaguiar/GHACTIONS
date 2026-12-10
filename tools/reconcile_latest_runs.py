#!/usr/bin/env python3
"""Reconcile each corpus workflow's last_completed_run with the LIVE latest run.

One API call per workflow (runs?per_page=1). Updates meta.json.last_completed_run
only - never the verdict (a verdict needs a review, not a badge).
Writes reports/live-drift-2026-12-09.md.
"""
import json, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
WF = CORPUS / "WORKFLOWS"
OUT_MD = CORPUS / "reports" / "live-drift-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "live-drift-2026-12-09.json"
REPO = "eltonaguiar/findtorontoevents_antigravity.ca"
FLOOR = 200


def gh(*a):
    r = subprocess.run(["gh", "api", *a], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[:300])
    return r.stdout


def remaining():
    try:
        return json.loads(gh("rate_limit"))["resources"]["core"]["remaining"]
    except Exception:
        return 9999


def main():
    pages = json.loads(gh(f"repos/{REPO}/actions/workflows?per_page=100", "--paginate", "--slurp"))
    live = {w["path"]: w for p in pages for w in p.get("workflows", [])}

    drift, recovered, regressed, nochange, missing = [], [], [], [], []
    for mp in sorted(WF.glob("*/meta.json")):
        slug = mp.parent.name
        m = json.loads(mp.read_text(encoding="utf-8"))
        path = m.get("path")
        lw = live.get(path)
        if not lw:
            missing.append(slug)
            continue
        if remaining() <= FLOOR:
            print("STOP: rate floor", file=sys.stderr)
            break
        try:
            # branch=main is mandatory: without it the latest run can be a failed
            # run on someone's PR branch and every workflow looks regressed
            # (2026-12-09: 250 false "regressions" all came from one branch).
            runs = json.loads(gh(f"repos/{REPO}/actions/workflows/{lw['id']}/runs?branch=main&per_page=1"))
        except Exception as e:
            print("ERR", slug, str(e)[:100], file=sys.stderr)
            continue
        rr = (runs.get("workflow_runs") or [{}])[0]
        new = {"id": rr.get("id"), "conclusion": rr.get("conclusion"),
               "at": rr.get("run_started_at") or rr.get("created_at") or rr.get("updated_at"),  # 2026-12-10: not updated_at - it is a metadata touch (see refresh_meta.py)
               "branch": rr.get("head_branch")}
        old = m.get("last_completed_run") or {}
        if new["id"] and new["id"] != old.get("id"):
            drift.append({"slug": slug, "old": old, "new": new, "state": lw["state"]})
            if old.get("conclusion") in ("failure", "timed_out", "startup_failure") and \
               new.get("conclusion") == "success":
                recovered.append(slug)
            elif old.get("conclusion") == "success" and \
                 new.get("conclusion") in ("failure", "timed_out", "startup_failure"):
                regressed.append(slug)
            m["last_completed_run"] = new
            m["workflow_state"] = lw["state"]
            mp.write_text(json.dumps(m, indent=1), encoding="utf-8")
        else:
            nochange.append(slug)

    out = {"generated_at": "2026-12-09", "checked": len(nochange) + len(drift),
           "drifted": len(drift), "recovered": recovered, "regressed": regressed,
           "not_in_actions": missing, "drift": drift}
    OUT_JSON.write_text(json.dumps(out, indent=1), encoding="utf-8")

    L = ["# Live run drift - 2026-12-09", "",
         f"Checked **{out['checked']}** workflows with one `runs?per_page=1` call each.",
         f"- Last run unchanged: **{len(nochange)}**",
         f"- Last run moved: **{len(drift)}**",
         f"- ... failure -> success (recovered): **{len(recovered)}**",
         f"- ... success -> failure (regressed): **{len(regressed)}**",
         f"- Not in Actions (residue): **{len(missing)}**", "",
         "Runs are read from **branch main only**. Reading the latest run from any branch",
         "made 250 workflows look regressed on 2026-12-09 when every one of those runs was",
         "on a single PR branch (`fix/ml-retrain-requirements-pin`) - the same bug #1664 fixed",
         "in the repo census. Verdicts are NOT auto-changed: a verdict needs a review, not a badge.", ""]
    if recovered:
        L += ["## Recovered (were red, now green - verdict still needs re-review)", ""] + \
             [f"- `{s}`" for s in recovered] + [""]
    if regressed:
        L += ["## Regressed (were green, now red - new failure)", ""] + \
             [f"- `{s}`" for s in regressed] + [""]
    L += ["## All drift", "", "| Workflow | Old run | Old | New run | New |", "|---|---|---|---|---|"]
    for d in drift[:80]:
        L.append(f"| `{d['slug']}` | {d['old'].get('id')} | {d['old'].get('conclusion')} | "
                 f"{d['new'].get('id')} | {d['new'].get('conclusion')} |")
    if len(drift) > 80:
        L.append(f"| ... +{len(drift)-80} more in JSON | | | | |")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"checked": out["checked"], "drifted": len(drift),
                      "recovered": len(recovered), "regressed": len(regressed),
                      "quota": remaining(), "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
