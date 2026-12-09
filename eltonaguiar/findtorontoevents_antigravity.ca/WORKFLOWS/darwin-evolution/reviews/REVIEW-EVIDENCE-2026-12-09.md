# darwin-evolution - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x1, rate_limited x28, timeout x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48169651935`  conclusion: `success`  duration: `772.0s`  branch: `d07d2dff981e`
- workflow file: `.github/workflows/darwin-evolution.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 1 |
| rate_limited | 28 |
| timeout | 1 |

### http_401_403
    2026-12-08T12:56:34.0560855Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 988

### rate_limited
    2026-12-07T17:57:37.4300361Z 2026-12-07 17:57:37,429 - StrategyRegistry - INFO - Strategy mut_ae3796e2c36d created
    2026-12-07T19:02:52.4319462Z 2026-12-07 19:02:52,429 - DNAEngine - INFO - Applied 7 mutations to strat_ad921d604863: ['timeframe', 'risk_profile', 'symbol', 'position_size', 'leverage', 'stop_loss_mul

### timeout
    2026-12-08T20:00:20.4838595Z 2026-12-08 20:00:20,483 - genome.onchain_data - WARNING - BTC dominance API failed: HTTPSConnectionPool(host='api.coingecko.com', port=443): Read timed out. (read timeout=

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 24 (44223 lines) from `runs/darwin-evolution/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
