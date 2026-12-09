# Review: schema-drift-watchdog

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48275460598 (#213, schedule, main, 2026-12-09T09:53Z)

## Evidence
    ##[warning]SCHEMA_DRIFT_ADDED at_raw_picks.reverse_split_affected (type=tinyint)
    ##[warning]SCHEMA_DRIFT_ADDED at_signal_outcomes.intrabar_skip_reason (type=varchar)

Two ADDED columns were detected and reported as warnings. That is the intended severity split in the file: `ADDED` is a
warning, `REMOVED`/`CHANGED` are `::error::` and fail. The four `::error` strings in the log are the script's own
branches for those harder cases (plus the no-baseline guard), i.e. echoed source.

## Reading
The watchdog works and its severity policy is deliberate: additive drift is tolerated, destructive drift is not. Worth
noting that the baseline is now two columns behind reality - someone should refresh it, otherwise the next `CHANGED` on
those columns will look like a fresh break.
