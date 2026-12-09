# prediction-market-agents - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x64, rate_limited x4 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48174409895`  conclusion: `success`  duration: `262.0s`  branch: `30f87f1678e0`
- workflow file: `.github/workflows/prediction-market-agents.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 64 |
| rate_limited | 4 |

### http_404_410
    2026-12-07T16:21:40.9102870Z 2026-12-07 16:21:40,909 WARNING HTTP 410 for https://data-api.polymarket.com/positions?user=0x7875b62d93522284742de2bd49c2729ac477e0ef&sizeThreshold=100&sortBy=CURRENT&lim
    2026-12-07T16:21:40.9553474Z 2026-12-07 16:21:40,955 WARNING HTTP 410 for https://data-api.polymarket.com/positions?user=0x9bbf8abf929eddbb4da10535cf4c02db33f4c59f&sizeThreshold=100&sortBy=CURRENT&lim

### rate_limited
    2026-12-07T16:23:18.4291652Z 2026-12-07 16:23:18,429 INFO   CONSENSUS: SHORT XRPUSDT — 1 sources, score=0.16, conf=67%
    2026-12-07T16:23:18.4292095Z 2026-12-07 16:23:18,429 INFO   CONSENSUS: SHORT BNBUSDT — 1 sources, score=0.19, conf=70%

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 15 (7186 lines) from `runs/prediction-market-agents/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
