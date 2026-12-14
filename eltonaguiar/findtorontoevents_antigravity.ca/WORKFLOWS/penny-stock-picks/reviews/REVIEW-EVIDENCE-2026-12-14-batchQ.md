# penny-stock-picks — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 48788075167 (workflow_dispatch, 2026-12-11T13:02:24Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T01:40Z

## Cited log lines

```
2026-12-11T13:11:42.3709097Z 2026-12-11 13:11:42 [penny_picks] ERROR: store_picks: API returned no usable JSON — local report retained
2026-12-11T13:11:42.3722241Z 2026-12-11 13:11:42 [penny_picks] INFO:   API:      FAILED
2026-12-11T13:12:43.7577359Z picks: HTTP 404 - skipping (transient API issue)
```

## What this establishes

The engine scored 246 candidates (96 passed) and committed the local report, but Step 5 posting picks to the API failed with HTTP 404 and the job still concluded success; the dependent track-picks job then found no picks (HTTP 404). The 2026-12-11 schedule run 48782104616 is also the last scheduled run and it failed outright (bash syntax error, exit 2) before fix commit 540424d903; this dispatch run is the post-fix validation and it proves the heredoc fix worked but the publish path is still broken.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`); log text read from the run's own log zip; source echoes (`[command]`, YAML bodies) excluded from the citations above.
