# Verify ai-model-portfolios-daily - 2027-01-01 (badge backlog, batch 21)

- Run: 53051903755 (newest run of this workflow, schedule, main)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2026-12-31T23:06:03.2121157Z [export_json] wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/pf_portfolios.json
2026-12-31T23:06:31.6699065Z uploaded /findtorontoevents.ca/audit/data/pf_portfolios.json
2026-12-31T23:06:32.6374591Z [main 57236958] chore(portfolios): daily PF snapshot [skip ci]
2026-12-31T23:06:32.6375267Z  124 files changed, 5649 insertions(+), 4092 deletions(-)
2026-12-31T23:06:42.3400856Z Pushed successfully on attempt 1
2026-12-31T22:59:03.9383676Z ##[warning]_coingecko_history failed for XRPUSDT: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3/coins/ripple/market_chart?vs_currency=usd&days=60
```

## Mechanism

run_daily produced its summary, export_json wrote pf_portfolios.json, the FTP deploy actually uploaded the per-model portfolios and pf_portfolios.json, and the snapshot commit 57236958 (124 files) was pushed on attempt 1.

## Caveat

Many per-symbol data-source warnings (CoinGecko 429, stooq 404, AlphaVantage no series, cryptocompare 401) - symbols fall back or drop silently; no failure marker and the deploy/push both succeeded.

## Next run must show

The same pushed commit and uploaded pf_portfolios.json, ideally with a per-symbol fallback count so dropped symbols are visible.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
