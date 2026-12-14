# badge-only T188 - `pod-emission-audit`

- run: [49217937636](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49217937636)
- event: schedule created `2026-12-14T05:14:49Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T05:15:30.2721982Z pod emission audit: 13 strategies, 7 phantom, 0 class-mismatch`
- supporting: `2026-12-14T05:15:30.2990781Z ##[warning]7 of 13 manifest strategies are phantom (0 rows in both tables)`
- supporting: `2026-12-14T05:15:30.7516990Z 11 passed in 0.23s`
- note: Cron `1 5 * * *`, 43 runs. Audited 13 manifest strategies: 7 phantom (POD-CRYPTO-VWAP-REVERSION vwap_reversion, POD-CRYPTO-BOLLINGER-MR bollinger_mr, POD-FABER-TAA faber_taa + faber_taa_paper_pilot, POD-FOREX-USDJPY-MOMENTUM FXMom, POD-ETF-DUAL-MOMENTUM etf_verified_dual_momentum, POD-CRYPTO-BTC4H-RSIMACD btc_4h_rsi_macd), 0 class-mismatch; emits ::warning by design; tests 11 passed in 0.23s. Phantom pods are an emission/data signal (same family as #2302), not a run failure.
- run id resolved from this workflow's own `pod-emission-audit.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 14:30 EST
