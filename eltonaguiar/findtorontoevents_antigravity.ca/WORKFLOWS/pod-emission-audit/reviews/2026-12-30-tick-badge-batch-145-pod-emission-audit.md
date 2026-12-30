# Badge batch 145 - pod-emission-audit

- **Verdict:** GREEN_VERIFIED
- **Run:** [52684528704](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52684528704) (latest completed run from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-30T05:10:04Z = 2026-12-30 00:10:04 EST - conclusion success)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52684528704/logs`; every quoted line below taken verbatim from the raw runtime log (source-echo lines rejected).

## Mechanism

Daily read-only POD emission audit: compares the strategy manifest against rows in the picks/intrabar tables, writes `reports/pod_emission_audit.json`, warns on phantom strategies (strict mode fails only on NEW phantoms beyond the baseline), and runs its own pytest suite.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T05:11:03.1378250Z pod emission audit: 13 strategies, 7 phantom, 0 class-mismatch
2026-12-30T05:11:03.1678619Z ##[warning]7 of 13 manifest strategies are phantom (0 rows in both tables)
2026-12-30T05:11:03.7798545Z 11 passed in 0.28s
```

## Caveat

7 of 13 manifest strategies have zero rows in both tables (POD-CRYPTO-VWAP-REVERSION/vwap_reversion, POD-CRYPTO-BOLLINGER-MR/bollinger_mr, POD-FABER-TAA/faber_taa and faber_taa_paper_pilot, POD-FOREX-USDJPY-MOMENTUM/FXMom, POD-ETF-DUAL-MOMENTUM/etf_verified_dual_momentum, POD-CRYPTO-BTC4H-RSIMACD/btc_4h_rsi_macd) - more than half the manifest is not emitting. The run is green because they sit in the baseline; that is recorded debt, not health. This workflow commits no artifact.

## What the next run must show

A lower phantom count (strategies wired to emit, or retired from the manifest), and the same `0 class-mismatch` with the self-tests green.
