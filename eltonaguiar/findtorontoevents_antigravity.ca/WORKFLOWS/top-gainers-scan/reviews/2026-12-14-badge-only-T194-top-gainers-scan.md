# badge-only T194 - `top-gainers-scan`

- run: [49375034539](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49375034539)
- event: schedule created `2026-12-14T19:38:34Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T19:39:28.8397886Z 19:39:28 [INFO] Scan complete — no picks this cycle.`
- supporting: `2026-12-14T19:39:24.3573117Z 19:39:24 [INFO] Filtered 28 delisted ticker(s) from seed list`
- supporting: `2026-12-14T19:39:24.3574031Z 19:39:24 [INFO] Checking 52 seed tickers via yfinance …`
- supporting: `2026-12-14T19:39:26.8970190Z 19:39:26 [INFO] yfinance: 4 tickers up ≥5% today from seed list`
- supporting: `2026-12-14T19:39:27.7305620Z 19:39:27 [INFO] NNDM: score=26 | vol=1.2x | day=7.4% | float=184.0M | price=$1.09`
- supporting: `2026-12-14T19:39:28.8396660Z 19:39:28 [INFO] No picks met the minimum score threshold.`
- note: GREEN_VERIFIED — 1,663 runs, cron `34,4 13-19 * * 1-5`. Real execution: filtered 28 delisted tickers from the seed list, checked 52 via yfinance (6 failed downloads: SKLZ, VVPR, GREE, RELI, DGLY, ANY), got 4 tickers up >=5%, scored 4 candidates — NNDM 26, QFIN 26, SIDU 23, WKHS 33 — then `No picks met the minimum score threshold.` and `Scan complete — no picks this cycle.`; nothing to commit (`No new picks to commit.`). Same no-picks outcome in 49369622872 (19:12Z) and 49363455100 (18:42Z). The score threshold is simply above 33 this cycle; no defect, but note that 3 of 3 runs checked produced zero picks so the badge green only means the scanner ran.
- run id resolved from this workflow's own `top-gainers-scan.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 17:56 EST
