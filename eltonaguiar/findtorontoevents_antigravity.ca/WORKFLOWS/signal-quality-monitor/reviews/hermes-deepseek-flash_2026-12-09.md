# Review: signal-quality-monitor

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48407578808 (#4360, schedule, main, 2026-12-09T21:18Z)
**Verdict: SILENT_FAILURE - the report was never written and the upload step is configured to ignore that**

## Evidence
    No files were found with the provided path: reports/quality/. No artifacts will be uploaded.

The upload step carries `if-no-files-found: ignore`, so an empty `reports/quality/` directory does not fail the job. The
Python step's own source writes `reports/quality/quality_report_%Y%m%d_%H%M.json` and `reports/quality/latest.json`, and
neither exists by upload time - so the report-generating step either did not reach its write block or wrote elsewhere.

## Why it is green
`ignore` is the correct default for an optional artifact and the wrong one for the *only* output of a monitor. The
workflow's product is the report; its absence is invisible at the badge level.

## Recommendation
1. Use `if-no-files-found: error` for a step whose artifact IS the deliverable.
2. Have the script fail if it cannot write `reports/quality/latest.json`.
3. The alert counters (`has_alerts=`, `alert_count=`) should be printed to the log too, so a missing file is not the only
   symptom.
