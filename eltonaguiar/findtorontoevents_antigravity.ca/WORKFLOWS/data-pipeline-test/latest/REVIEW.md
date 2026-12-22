# data-pipeline-test — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 50989456194 (schedule, created 2026-12-22T06:21:31Z, completed 2026-12-22T06:26:32Z, conclusion success, head `7c7dc0a1aa`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T07:15Z

## Cited log lines

```
test-data-sources	Test data fetcher	2026-12-22T06:23:34.8167288Z INFO:data_fetcher_enhanced:✓ Successfully fetched from okx
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6110995Z === DATA SOURCE HEALTH ===
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6111898Z OK BTC/USDT: 300 rows
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6112293Z OK ETH/USDT: 300 rows
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6112642Z OK EUR/USD: 41 rows
test-data-sources	Commit health report	2026-12-22T06:26:26.5466379Z Pushed successfully on attempt 4
```

## What this establishes

All three sources the workflow exists to test returned data in the post-merge run, the run concluded success, and the health report was committed (`ff79b45e2dd7`). The earlier SILENT_FAILURE on run 49186843286 (2026-12-14: green while BTC/USDT and ETH/USDT had 0 rows because the healthcheck exited on `any()`) was fixed by PR #2520 (merged 2026-12-22T01:53:53Z, merge commit `8d356fec5c7e30df5b21d85b359f81e97bbe5961`): `tools/data_pipeline_healthcheck.py` now exits 1 if ANY expected source fails, and `data_fetcher_enhanced.py` `validate_data_freshness` is interval-aware (interval + 15 min, 75 min for 1h candles).

Pre-merge run 50935588453 (2026-12-22T00:30:11Z) was still green with `FAIL BTC/USDT: 0 rows` / `FAIL ETH/USDT: 0 rows`; the post-merge run 50989456194 shows 300 rows for both. `binance` remains geo-blocked (HTTP 451) on the runner and OKX served the crypto frames — environmental, not a workflow defect.

## Caveat

The health-report push needed 4 attempts (`Pushed successfully on attempt 4`) because main moves fast; it landed. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-postfix.md`.

## Whole-log scan (promotion condition 3: no other producer failed)

`gh run view 50989456194 --log` = 597 lines. Grep for `ERROR|Exception|Traceback|failed|FAIL|Error` returned 24 lines, all accounted for:
- `2026-12-22T06:23:32.7657197Z ERROR:data_fetcher_enhanced:binance: All 5 attempts failed` and `2026-12-22T06:24:20.0644888Z ERROR:data_fetcher_enhanced:binance: All 5 attempts failed` — binance HTTP 451 geo-block on the runner; OKX succeeded on attempt 1 for both BTC/USDT and ETH/USDT (`2026-12-22T06:23:34.8167288Z INFO:data_fetcher_enhanced:✓ Successfully fetched from okx`).
- `2026-12-22T06:25:22.2902503Z ERROR:data_fetcher_enhanced:alphavantage: All 5 attempts failed` ("This is a premium endpoint") — forex fell through to `frankfurter: Success on attempt 1`, result `OK EUR/USD: 41 rows`.
- `Push failed on attempt 1 (ref-lock race)`, `Push failed on attempt 2 (ref-lock race)`, `Push failed on attempt 3, backing off 12s...` — followed by `2026-12-22T06:26:26.5466379Z Pushed successfully on attempt 4`.

Every step of job `test-data-sources` concluded success; the only failed producers were upstream exchanges the workflow is designed to fall back from, and every fallback produced rows.
