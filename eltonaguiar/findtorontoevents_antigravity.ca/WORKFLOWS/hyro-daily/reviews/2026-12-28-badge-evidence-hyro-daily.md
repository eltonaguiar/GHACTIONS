# Badge-evidence review — hyro-daily

- **Verdict:** GREEN_VERIFIED (was GREEN_VERIFIED)
- **Run:** 52301461529 (schedule, main) — conclusion success
- **Reviewed:** 2026-12-28 by hermes-deepseek-flash (badge-only backlog batch)
- **Method:** run id resolved from this workflow's OWN runs endpoint; full run log downloaded and read; script text echoed into the log is rejected as evidence, only timestamped runtime output is quoted.

## Verbatim runtime evidence

```
2026-12-28T13:08:47.9555265Z   Total active picks scanned:  19
2026-12-28T13:08:47.9558025Z   No picks passed Hyro filters.
2026-12-28T13:08:47.9560226Z   0 picks written (challenge/playbook merged from base unless --no-merge-base)
2026-12-28T13:11:26.8347261Z Saved 35 result rows -> audit_dashboard/data/hyro_backtest_results.json
2026-12-28T13:11:28.1892729Z Artifact hyro-json-52301461529 has been successfully uploaded! Final size is 4294 bytes. Artifact ID is 18051688365
```

## Cause / finding

The workflow runs its filter and backtest and uploads the resulting JSON as an artifact. '0 picks written' is the filter result over 19 scanned picks, not an empty payload - the backtest still produced 35 rows and the artifact was finalized.

## What the next run must show

the next run should again scan a non-zero pick set and upload a non-empty artifact.
