# `A/B Analysis + Zero-PnL Audit`: a green run that was reporting FAIL, and what the verdicts say

## The defect

Run `48319803457` was green at every step. Two of them printed verdicts contradicting that:

```
step 11  DB_MISSING   db_pf=None  dash_pf=3.39          (verdict_counts {'DB_MISSING': 1})
step 12  ADJ SR=-0.2361 DSR=0.0 | GATE: FAIL (need DSR>=0.85)
```

Layer one is the mask: seven steps carried `continue-on-error: true` plus `|| echo "... non-fatal"`. Layer two is
inside `tools/cot_step7_friction_adjusted_mc.py`: it computes `overall_gate`, prints it, and **returns 0**. Its only
`sys.exit` calls are argument guards, so unmasking alone would still not have failed anything.

## Fix (PR #1880)

The masks stay - a failed producer would skip `Commit results` and silently stop the daily refresh. A final
aggregator (`if: always()`) reads each step's **pre-mask** `outcome` and exits 1 on a crash, while surfacing both
verdict payloads as `::warning` and embedding them in the job summary. Q7 now recognises the pattern
(`steps.<id>.outcome` read by another step = outcome-compensated) and reports the count instead of the finding.

Validated on `main`, run **`48468941048`**: `# all 7 steps succeeded`, two warnings, both payloads in the summary.

---

# What the verdicts actually say — the answer to "would this be profitable"

These are the files the workflow wrote on that run, quoted from the job summary.

## 1. `copy_trader_clones` — dashboard PF 3.39, no DB row, 7 months stale

| field | value |
|---|---|
| DB row | **null** (`DB_MISSING`) |
| dashboard n | 120 |
| wins / losses | 11 / 4 |
| win rate | 73.3% |
| profit factor | **3.39** |
| total pnl | +20.91% |
| max drawdown | 4.0% |
| **last_signal_at** | **2026-05-08T00:20:54Z** |

Two things are wrong at once, and neither is the PF arithmetic:

1. **The DB cannot corroborate it.** `verify_system_pf` looks for the strategy's rows in `trading_picks` and finds
   nothing, so the published PF has no backing record.
2. **The sample is 15 decided trades** (11 + 4), reported beside `n=120`. A 3.39 PF on 15 trades is not a
   measurement of edge; it is a small-sample artifact. And `last_signal_at` is **2026-05-08** - the strategy has not
   emitted for seven months, yet the dashboard still presents it as a live 3.39.

## 2. CT=F COT positioning — the DSR gate and the ruin simulation

Gate inputs (the corpus rule: state V, N and how it was built): **n = 9 trades**, `n_trials = 500`,
`sims = 10,000`, `seq_trades = 50`, friction 0.5 ticks/fill x 2 fills + $10 round-trip commission,
vol-state = rolling-20 |pnl| stdev quartile.

| metric | raw | friction-adjusted |
|---|---|---|
| mean pnl/trade | -1.00% | **-1.01%** |
| wins / losses | 2 / 7 | 2 / 7 |
| Sharpe | -0.2328 | **-0.2361** |
| expected SR under 500 trials | 3.0525 | 3.0525 |
| z | -9.26 | -9.27 |
| **DSR** | **0.0** | **0.0** |
| gate (needs DSR >= 0.85) | **FAIL** | **FAIL** |

Risk-of-ruin Monte Carlo, friction-adjusted, 50-trade sequences:

| starting capital | margin-call rate | mean final equity | median | p05 | max DD (mean) |
|---|---|---|---|---|---|
| $5,000 | **97.52%** | $685 | $578 | -$439 | 90.9% |
| $10,000 | **89.46%** | $1,441 | $816 | -$478 | 91.5% |
| $25,000 | **34.01%** | $8,371 | $6,719 | -$239 | 75.1% |
| $50,000 | **0.12%** | $31,906 | $31,772 | $15,889 | 42.4% |

**Read plainly:** at any account size a retail trader would actually use, this strategy is a coin-flip on the
short side of ruin - 97.5% margin-call probability at $5k, 89.5% at $10k. The DSR of 0.0 with a *negative* Sharpe
and an expected SR of 3.05 under 500 trials means the observed performance is indistinguishable from noise, and
specifically noise drawn from a distribution whose best-of-500 looks far better than it did. The gate's own rule
text: *"CT=F NOT LIVE_ELIGIBLE if DSR < 0.85"*.

That is the correct conclusion, correctly computed, and until this change it was printed into a green run.

## The caveat the tool states about itself

> v1 vol-state proxy uses rolling-|pnl|-stdev quartile because `trading_picks` lacks per-trade ATR.

So the friction model is a proxy. It does not change the sign: n=9 with mean -1.0% and 2 wins cannot clear a DSR
gate at any plausible friction setting.

## Where the output goes

Both files land in `audit_dashboard/data/`, are committed by the workflow's own commit step, and are not read by
`/audit` - they are diagnostic sidecars. Until this change, nobody saw them; now they are in the job summary of
every run and the two verdicts are annotated.
