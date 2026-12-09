# battleground-mass-backtest - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x4, rate_limited x1

## Run under review

- run id: `45782875832`  conclusion: `success`  duration: `1747.0s`  branch: `d0cc614aed25`
- workflow file: `.github/workflows/battleground-mass-backtest.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 4 |
| rate_limited | 1 |
| error_line | 200 |

### module_not_found
    2026-11-26T08:45:20.1874627Z [669/869] baby_strategies/backtest_vpcr ... ERROR: Import error: No module named 'yfinance' [0.0s]
    2026-11-26T08:47:52.6769651Z [736/869] baby_strategies/hoffman_new_strategy ... ERROR: Import error: No module named 'yfinance' [0.0s]

### rate_limited
    2026-11-26T08:42:54.5239777Z [429/869] web_ai/rsi_mean_cross ... FAILED (Sharpe=-8.56, WR=30.0%, DD=8.2%) [0.9s]

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (3835 lines) from `runs/battleground-mass-backtest/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
