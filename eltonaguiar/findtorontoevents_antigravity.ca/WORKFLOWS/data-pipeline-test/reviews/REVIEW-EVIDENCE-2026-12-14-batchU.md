# data-pipeline-test — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 49186843286 (schedule, attempt 1, created 2026-12-14T00:42:56Z, Data Pipeline Reliability Test)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T05:10Z

## Cited log lines

```
2026-12-14T00:46:02.0574920Z ERROR:data_fetcher_enhanced:All crypto sources failed for BTC/USDT
2026-12-14T00:48:36.7692482Z FAIL BTC/USDT: 0 rows
2026-12-14T00:48:36.7692830Z FAIL ETH/USDT: 0 rows
2026-12-14T00:48:36.7693123Z OK EUR/USD: 41 rows
```

## What this establishes

Two of the three sources the workflow exists to test returned nothing (both crypto pairs 0 rows) and the run is green, committed its health report, and pushed.

## Defect

`tools/data_pipeline_healthcheck.py` ends with:

    ok_any = any(r.get("success") for r in results["sources"].values())
    sys.exit(0 if ok_any else 1)

EUR/USD succeeding is enough to satisfy `any()`, so the job exits 0 while BTC/USDT and ETH/USDT are empty — every six hours. The workflow's only alert path is `- name: Alert on failures` with `if: failure()`, which therefore never runs; the `Data Pipeline Failure Detected` issue alert is dead code for any partial outage, and has been for as long as one asset class has data. The cause of the crypto zeros is environmental, not a code bug: `binance ... exchangeInfo 451` (restricted location) on all 5 attempts and `bybit ... 403 Forbidden (CloudFront: block access from your country)` on all 5, with okx/kucoin returning frames that then scored 0 rows. Fix: require success per expected symbol (`all()`, or an explicit required-source set) so partial loss fails the step and the existing alert fires.

## Caveat

The workflow voluntarily routes the API key as `ALPHA_VANTAGE_KEY: ${{ secrets.ALPHA_VANTAGE_API_KEY }}`; the in-file comment records that the historically wrong name `secrets.ALPHA_VANTAGE_KEY` never existed, which is why forex falls back to the daily source. No secret exposure: `DB_PASSWORDS_JSON` and `DB_PASS_STOCKS` are masked in the log.

## Method

Run id resolved from this workflow's own `/actions/workflows/data-pipeline-test.yml/runs?branch=main&per_page=10` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`/`printf` source, `print(` source, YAML bodies) were excluded before framing — where a fact could not be established from a log line it is labelled as external evidence and sourced.
