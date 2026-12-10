# 2026-12-10T09:05Z — the workflow now says out loud that its own scanner is significantly below chance

## Chain

1. **Cycle 324 (#1951)** fixed `_mc_binomial_significance()` in the deployed PHP: the ladder was one-sided and mirrored for
   negative z, and `$is_sig` required `z > 0`, so a 4.6% win rate over 153 resolved signals (z = -11.24) was reported as
   `is_significant: false, p_value: 0.9995`. Verified live: `p_value 0.001, direction below_chance, CI [2.2, 9.1]`.
2. **Cycle 325 (#1955)** makes the workflow consume it. `Print stats` printed `Win Rate: 4.6%` beside
   `Avg P&L: -0.43%` and said nothing; there was nothing truthful it *could* say before the PHP fix.

## Verified on a real run

Run `48511023109` (`completed success`, dispatched on `main`):

```
 Win Rate: 4.6%
##[warning]WR 4.6% over n=153 resolved signals, z=-11.24 p=0.001, 95% CI 2.2-9.1. The scanner buys already-pumped
            pairs long-only with a 2h horizon; this is a finding about the strategy, not a failure of this run.
##[warning]best score this scan is 46, below the 70 threshold - mc_winners receives nothing, so total_scans and
            last_scan freeze even though the scan ran
```

The second warning is the pre-existing threshold explanation: this scan's best score was **46 against a 70 threshold**, so
`mc_winners` received nothing. That is why the ledger can appear frozen on a run that did scan - the scanner is finding
nothing worth recording, not failing to run.

## Why a warning and not a failure

An anti-predictive strategy is a finding about the strategy, not a defect in the run. Failing the job would make the
workflow red for a reason no code change can fix (you cannot fix a scanner by failing its cron), which is the same
distinction the corpus drew for `cross-db-audit` in cycle 323.

## The standing answer to "would we be profitable"

No, and now the number is on the run page: 7 wins in 153 resolved, 95% CI 2.2-9.1%, avg `pnl_pct` -0.43%, long-only, 2h
horizon, buying pairs that already pumped. The 95% CI upper bound (9.1%) is nine points below break-even for a 1:1 payoff.
