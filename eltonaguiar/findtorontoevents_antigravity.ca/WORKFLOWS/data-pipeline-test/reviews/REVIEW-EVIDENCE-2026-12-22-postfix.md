# data-pipeline-test — post-fix re-review 2026-12-22

**Verdict: GREEN_VERIFIED**

**Run:** 50989456194 (event: schedule, attempt 1, created 2026-12-22T06:21:31Z, completed 2026-12-22T06:26:32Z, conclusion: success, head `7c7dc0a1aa`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 02:15 EST (2026-12-22T07:15Z)

## Why the 2026-12-14 SILENT_FAILURE is resolved

The defect recorded against run 49186843286 (2026-12-14T00:42:56Z, `reviews/REVIEW-EVIDENCE-2026-12-14-batchU.md`) was that `tools/data_pipeline_healthcheck.py` ended with

```
ok_any = any(r.get("success") for r in results["sources"].values())
sys.exit(0 if ok_any else 1)
```

so EUR/USD succeeding was enough for the job to exit 0 while BTC/USDT and ETH/USDT returned 0 rows, and the `if: failure()` alert could never fire.

Fixed by PR #2520 "fix(data): interval-aware freshness check + fail-closed healthcheck (Data Pipeline Reliability Test was green with BTC/ETH 0 rows)", merged 2026-12-22T01:53:53Z, merge commit `8d356fec5c7e30df5b21d85b359f81e97bbe5961`:
- `tools/data_pipeline_healthcheck.py` now fails closed: `failed = [symbol for symbol, result in results["sources"].items() if not result.get("success")]` followed by `sys.exit(1 if failed else 0)`.
- `data_fetcher_enhanced.py` `validate_data_freshness` is interval-aware: default `limit_minutes = (interval_minutes + 15)`, i.e. 75 minutes for 1h candles, so the 1h candle opened up to 75 minutes ago is accepted as fresh.
- New tests `tests/test_data_fetcher_enhanced_freshness.py` (15 passed on origin/main at `12bfcb959d55`).

## Cited log lines (run 50989456194)

```
test-data-sources	Test data fetcher	2026-12-22T06:22:47.5142953Z WARNING:data_fetcher_enhanced:binance: Attempt 1 failed: binance GET https://api.binance.com/api/v3/exchangeInfo 451  {
test-data-sources	Test data fetcher	2026-12-22T06:23:34.8165412Z INFO:data_fetcher_enhanced:okx: Success on attempt 1
test-data-sources	Test data fetcher	2026-12-22T06:23:34.8167288Z INFO:data_fetcher_enhanced:✓ Successfully fetched from okx
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6110995Z === DATA SOURCE HEALTH ===
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6111898Z OK BTC/USDT: 300 rows
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6112293Z OK ETH/USDT: 300 rows
test-data-sources	Test data fetcher	2026-12-22T06:25:22.6112642Z OK EUR/USD: 41 rows
test-data-sources	Commit health report	2026-12-22T06:26:26.5466379Z Pushed successfully on attempt 4
```

## Side effect on main

`data_source_health.json` committed as `ff79b45e2dd7` (2026-12-22 06:25:23 +0000, "chore: update data source health report [skip ci]"):
`tested_at` `2026-12-22T06:22:47.071462`; BTC/USDT success rows 300 latest `2026-12-22 06:00:00`; ETH/USDT success rows 300 latest `2026-12-22 06:00:00`; EUR/USD success rows 41 latest `2026-12-21 00:00:00`.

Compare the pre-merge run 50935588453 (2026-12-22T00:30:11Z): conclusion success but log lines `FAIL BTC/USDT: 0 rows` / `FAIL ETH/USDT: 0 rows` / `OK EUR/USD: 41 rows` (KuCoin returned a 33.6-minute-old candle that the old fixed 15-minute freshness check rejected). The post-merge run records 300 rows for both crypto pairs.

## Caveats (not defects of this workflow)

- `binance` is still geo-blocked on the GitHub-hosted runner (HTTP 451 on `exchangeInfo`); OKX served both crypto frames (`okx: Success on attempt 1`). This is the environmental condition the 2026-12-14 review noted.
- The health-report push needed 4 attempts (`Pushed successfully on attempt 4`) because main moves fast; it landed.

## Whole-log scan (promotion condition 3: no other producer failed)

`gh run view 50989456194 --log` = 597 lines. Grep for `ERROR|Exception|Traceback|failed|FAIL|Error` returned 24 lines, all accounted for:
- `2026-12-22T06:23:32.7657197Z ERROR:data_fetcher_enhanced:binance: All 5 attempts failed` and `2026-12-22T06:24:20.0644888Z ERROR:data_fetcher_enhanced:binance: All 5 attempts failed` — binance HTTP 451 geo-block on the runner; OKX succeeded on attempt 1 for both BTC/USDT and ETH/USDT (`2026-12-22T06:23:34.8167288Z INFO:data_fetcher_enhanced:✓ Successfully fetched from okx`).
- `2026-12-22T06:25:22.2902503Z ERROR:data_fetcher_enhanced:alphavantage: All 5 attempts failed` ("This is a premium endpoint") — forex fell through to `frankfurter: Success on attempt 1`, result `OK EUR/USD: 41 rows`.
- `Push failed on attempt 1 (ref-lock race)`, `Push failed on attempt 2 (ref-lock race)`, `Push failed on attempt 3, backing off 12s...` — followed by `2026-12-22T06:26:26.5466379Z Pushed successfully on attempt 4`.

Every step of job `test-data-sources` concluded success; the only failed producers were upstream exchanges the workflow is designed to fall back from, and every fallback produced rows.

## Method

Run id resolved from this workflow's own `/actions/workflows/data-pipeline-test.yml/runs` listing (`gh run list --workflow data-pipeline-test.yml`); the post-merge scheduled run is reviewed. Every cited line was checked as an exact substring of `gh run view 50989456194 --log`; the main-side values were read with `git show origin/main:data_source_health.json` after `git fetch origin main`. The code was read on `origin/main` (`tools/data_pipeline_healthcheck.py`, `data_fetcher_enhanced.py`).
