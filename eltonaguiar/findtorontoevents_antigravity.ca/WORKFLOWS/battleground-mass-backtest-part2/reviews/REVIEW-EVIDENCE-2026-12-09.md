# battleground-mass-backtest-part2 - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x4

## Run under review

- run id: `45782869582`  conclusion: `success`  duration: `566.0s`  branch: `e20605059ef0`
- workflow file: `.github/workflows/battleground-mass-backtest-part2.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 4 |
| error_line | 70 |

### module_not_found
    2026-11-26T08:25:41.4789388Z [20/220] baby_strategies/backtest_vpcr ... ERROR: Import error: No module named 'yfinance' [0.0s]
    2026-11-26T08:28:06.5649753Z [87/220] baby_strategies/hoffman_new_strategy ... ERROR: Import error: No module named 'yfinance' [0.0s]

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (2608 lines) from `runs/battleground-mass-backtest-part2/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
