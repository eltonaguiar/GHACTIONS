# Review: backup-verify

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Runs:** #13/#11/#10 all `workflow_dispatch`, 2026-11-26
**Run id:** 45782858761  (recovered 2026-12-09T22:30:56Z from the downloaded log archive of this run; archive filename is the run id, matched to the cited timestamp ±?s)
**Verdict: GREEN_VERIFIED on dispatch - but the SCHEDULE HAS NEVER FIRED**

## Two separate facts
1. **The job works when dispatched.** The 2026-11-26 runs verify proxies and report counts:
   `[backup-verify] trading_picks proxy: COUNT = 1021`, `[backup-verify] at_pick_outcomes proxy: COUNT = 48`, and the
   failure path is real (`FAILURES DETECTED` + `/tmp/bv_failures.txt`). 0 `::error`, 1 swallow tail.
2. **The cron produces no runs.** `on: schedule: cron: "34 6 15 * *"` (15th monthly, 06:00Z), workflow state active -
   and `runs?event=schedule` returns **[]**. Every recorded run is a manual dispatch.

## Corroboration, not a new discovery
The workflow file itself already carries a note dated 2026-12-09: *"GitHub recorded 0 schedule-event runs for this
workflow despite this cron being present and workflow state=active (dispatch runs only)"*. My check confirms it
independently. Because the cron is monthly, "no run since 2026-11-26" is consistent with either a dead schedule or a
schedule that has not reached its first 15th since the block landed - the in-file note and the empty
`event=schedule` list together favour "never fired".

## Recommendation (owner)
Treat monthly-restore-verification as unverified until it fires: dispatch it once manually, then confirm a
`event=schedule` run appears on the next 15th. A backup you have never restored is a hypothesis, not a backup.
