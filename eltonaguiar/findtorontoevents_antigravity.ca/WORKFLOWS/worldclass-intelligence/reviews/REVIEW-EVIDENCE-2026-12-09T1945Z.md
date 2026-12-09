# worldclass-intelligence — SILENT_FAILURE (confirmed, mechanism sharpened)

**Run:** 48292246878 (2026-12-09T11:31Z, `schedule` `30 11 * * 1-5`, conclusion: success)
**Verdict:** SILENT_FAILURE stands. The work is done and then thrown away.

## It computes real things

```
schedule='30 11 * * 1-5' -> slot=dow=1-5/hour=11 (... valid=true)
CRYPTO  : regime=bull       hurst=1.0000 (trending)
FOREX   : regime=sideways   hurst=1.0000 (trending)
DXY: 104.80 (20d change: 0.67%)
Macro Score: 67.56999969482422/100 (bullish)
Cross-asset signals: 3 computed
  gold_to_crypto: {'signal': 'bearish', 'strength': 50}
Fetched 20 closed trades
Saved: 2026-12-09 11:35:08 [signal_bundles] INFO: Bundle data saved
```

## Where the bundle goes: nowhere

The stored `workflow.yml` has **no `upload-artifact`, no `git push`, no `git commit`**. The bundle is
written to a path under `/home/runner/work/...`, and the runner is destroyed at job end. It also carries
`continue-on-error: 18` and `|| true: 5`, so any failing producer step is invisible by construction.

That is the same defect class as `battleground-mass-backtest`: a green run that produces an artifact no
consumer can ever read.

## Two metric defects visible in the same log

1. `hurst=1.0000` for **both** CRYPTO and FOREX. Hurst = 1.0 is a degenerate value (a pure trend with no
   mean reversion); identical 1.0000 across two asset classes whose regimes are then reported as
   *different* (`bull` vs `sideways`) says the Hurst input is not being computed on the data it claims.
2. Weight allocation on absurd sample sizes: `[+] RSI(2) Scalp weight=1.100 sharpe=+50.43 wr=100.0% (n=2)`.
   A Sharpe of +50 from **2** observations drives a weight above 1.0, while `Challenger Bot STOCK
   WR=0.00% Kelly=0.0000 (n=5)` is zeroed on 5. Sizing decisions are being made on noise.

## What the next run must show

An `upload-artifact` or a commit that actually carries the bundle, plus `hurst` strictly inside (0,1) and
differing between classes, and weights that refuse to allocate below a stated minimum n.
