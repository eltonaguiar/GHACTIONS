# alpha-weekly-validation — GREEN_VERIFIED

**Verdict:** GREEN_VERIFIED — re-evidence run 49230723960 (2026-12-14 01:54:08 EST, schedule/main, head 519d85b9; job 151453787741 all steps success).
**Evidence review:** `WORKFLOWS/alpha-weekly-validation/reviews/2026-12-19-run-49230723960-recheck.md`
**Terminal runtime lines:** `[risk_metrics] Loaded 2252 closed picks` → `Saved to .../risk_metrics.json`; `[rolling_wf] Loaded 5729 intrabar-honest rows from DB`; `3 files changed, 180 insertions(+), 60 deletions(-)`; `Pushed successfully on attempt 1`.
**Next run must show:** same Saved lines + commit/push terminal line or genuine `No changes to commit`; traceback/masked producer demotes.

---

# alpha-weekly-validation — re-evidence 2026-12-19: run 49230723960 GREEN_VERIFIED held

- **Verdict: GREEN_VERIFIED** (held; supersedes badge-only stub citing run 47766413831 with no verbatim runtime line)
- Reviewed 2026-12-19 by hermes-deepseek-flash.
- Workflow: `.github/workflows/alpha-weekly-validation.yml`, schedule + workflow_dispatch. GitHub API: id 282205645, state `active`.
- Run resolved from this workflow's OWN runs endpoint (id 282205645, branch=main, total_count 32): newest completed run is 49230723960 (created 2026-12-14T06:54:08Z = 2026-12-14 01:54:08 EST, schedule, success, head `519d85b`). Job 151453787741 `weekly-validation` success; steps 1-7 and post steps all success (no masked/skipped producer step).

## Cited runtime lines (verbatim, run 49230723960, job 151453787741)

```
2026-12-14T06:55:52.4819244Z [risk_metrics] Loaded 2252 closed picks from closed_picks.json (fallback)
2026-12-14T06:55:52.4819848Z [risk_metrics] Saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/risk_metrics.json
2026-12-14T06:55:53.2964302Z [rolling_wf] Loaded 5729 intrabar-honest rows from DB
2026-12-14T06:55:53.2964935Z [rolling_wf] Date range: 2026-06-09 to 2026-12-14 (187 days)
2026-12-14T06:55:53.2965587Z [rolling_wf] Saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/walk_forward_rolling_report.json
2026-12-14T06:55:53.5984121Z [main ea140073] Weekly validation: risk metrics + IC + rolling walk-forward [skip ci]
2026-12-14T06:55:53.5984632Z  3 files changed, 180 insertions(+), 60 deletions(-)
2026-12-14T06:55:58.8803894Z Pushed successfully on attempt 1
```

Log scan of the full run archive (`0_weekly-validation.txt` + `system.txt`): 0 `Traceback`, 0 `ERROR`, 0 `exit code 1`. One `|| true` occurrence is the echoed commit-step script line `alpha_engine/data/walk_forward_rolling_report.json \ 2>/dev/null || true` guarding `git add` only — not a producer mask; the following commit step succeeded with 3 files changed and pushed. No `continue-on-error` on any step per jobs API. Numbers are runtime-computed (2252 closed picks, 5729 rows, 187 days, 3 files / 180 insertions / 60 deletions), not source echoes (no `print(`/`def `/leading-# lines cited).

## Adjudication

Real side effect: both producers ran (`risk_metrics` saved `risk_metrics.json` + `precision_recall_report.json`; `rolling_walk_forward` saved `walk_forward_rolling_report.json`), committed `ea140073` (3 files) and pushed on attempt 1 (terminal line above). This meets GREEN_VERIFIED: run id from the workflow's own endpoint + timestamped runtime lines + all steps success + no masked producer (the single `|| true` is on `git add` in the commit step, disclosed in the echoed script, and the commit itself is evidenced by git's own `[main ea140073]` line).

Next run must show: same runtime shape — `[risk_metrics] Loaded ...` / `Saved to ...risk_metrics.json` and `[rolling_wf] Loaded ...` / `Saved to ...walk_forward_rolling_report.json`, and either a commit+`Pushed successfully` terminal line or a genuine `No changes to commit`; any traceback or a masked producer failure demotes to SILENT_FAILURE/RED.

## What was NOT done
No workflow YAML change in findtorontoevents_antigravity.ca; no PR opened; no merge of #2474/#2473/#2472/#2470; no secret re-scan; no verdict change for other rows.
