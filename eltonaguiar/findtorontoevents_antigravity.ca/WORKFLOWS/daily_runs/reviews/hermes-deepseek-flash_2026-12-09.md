# Review: daily_runs

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** #202 (schedule, 2026-12-09T00:36Z) · daily
**Run id:** 48197485753  (recovered 2026-12-09T22:30:56Z from the downloaded log archive of this run; archive filename is the run id, matched to the cited timestamp ±270.0s)
**Verdict: SILENT_FAILURE - every API call is failing on an empty base URL, and the job is green**

## Evidence
    SM_API_BASE:                      <- the variable is EMPTY in the run environment
    2026-12-09 00:41:40 [utils] ERROR: POST ingest_regime failed: Invalid URL '/regime.php?action=ingest_regime&key=': No scheme supplied.
    2026-12-09 00:41:41 [utils] ERROR: GET list failed: Invalid URL '/live_signals.php?action=list&key=': No scheme supplied.
    2026-12-09 00:41:42 [utils] ERROR: GET meta_label_training_data failed: Invalid URL '/regime.php?...': No scheme supplied.
    2026-12-09 00:41:43 [utils] ERROR: GET get_position_sizing failed: Invalid URL '/regime.php?...': No scheme supplied.
    algo_stats API failed or returned no data
    Updated Kelly for 0 algorithm/asset combos

## Reading
`SM_API_BASE` resolves to the empty string, so every request is built as a relative path with no scheme and fails
before it leaves the runner. The job still concludes `success` because each call is wrapped and logged, not raised.
The downstream effect is concrete: **Kelly updated for 0 combos** - the daily run produced nothing.

This is the clearest silent failure in the batch: it is not an upstream outage and not a slow API. A required variable
is unset (or the secret was renamed), and nothing fails.

## Recommendation (owner)
1. Add a preflight: fail the job when `SM_API_BASE` is empty, before any API call.
2. Wire the variable (it is referenced as `SM_API_BASE` in the run env; confirm the secret name against the workflow).
3. Assert non-zero: if `Updated Kelly for 0 combos` appears twice in a row on a scheduled run, that is a defect, not a
   quiet day.
