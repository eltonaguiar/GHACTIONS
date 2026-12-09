# quan-engine-live - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded failure

## Run under review

- run id: `48174648881`  conclusion: `failure`  duration: `179.0s`  branch: `1027d1f804de`
- workflow file: `.github/workflows/quan-engine-live.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `failure`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 12 |
| rate_limited | 2 |
| error_line | 38 |

### module_not_found
    2026-12-07T18:22:02.9378836Z Could not import CorrHMATrend: No module named 'paper_trading'
    2026-12-07T18:23:10.3188400Z 2026-12-07 18:23:10,318 [ERROR] quan_engine.audit_push: audit_trail package not available: No module named 'audit_trail'

### rate_limited
    2026-12-08T16:47:47.9740841Z 2026-12-08 16:47:47,973 [QuanEngine.Scanner] INFO: ETCUSDT: Regime=MEAN_REVERSION, H=0.429
    2026-12-08T20:26:07.4296961Z 2026-12-08 20:26:07,429 [QuanEngine.MarketAnalysis] INFO: COMPUSDT: NEUTRAL (buy=73.0, sell=75.0) regime=TRENDING H=0.582

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 34 (28972 lines) from `runs/quan-engine-live/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
