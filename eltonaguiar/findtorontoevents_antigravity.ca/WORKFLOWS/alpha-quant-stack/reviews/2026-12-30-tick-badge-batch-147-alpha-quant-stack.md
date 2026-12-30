# Badge batch 147 - alpha-quant-stack

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52694604789](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52694604789) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52694604789/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Runs the KAMA+ATR+Regime quant-stack scan through the alpha engine full cycle, gated by a wiring check that the three strategies are registered in `scanner.py`, then commits any data change.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T06:27:40.6971007Z [quant-stack-gate] 3 strategies registered: ['kama_atr_trend', 'kama_mean_reversion', 'kama_regime_adaptive']
2026-12-30T06:27:40.6972439Z [quant-stack-gate] OK: scanner.py merges all 3 quant-stack strategies into the full-cycle strategy set
2026-12-30T06:27:40.6838057Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
2026-12-30T06:27:40.8159429Z No data changes to commit
```

## Caveat

The wiring gate proves the strategies are registered, but this run produced no data change (idempotent/no-op output) and Binance Futures was disabled for the session, so futures data was not part of the scan.

## What the next run must show

A run whose scan changes at least one data file (so the push path is exercised) or a stated reason the stack is expected to be flat, with Binance Futures enabled.
