# mercury2-scan - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48169173663`  conclusion: `success`  duration: `267.0s`  branch: `dc27ac804299`
- workflow file: `.github/workflows/mercury2-scan.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 2 |

### rate_limited
    2026-12-08T12:50:30.4313736Z 2026-12-08 12:50:30,429   [ETHFIUSDT] prob=0.6453 rsi=37.1 above_200=0 funding_z=0.00
    2026-12-08T17:49:00.4310166Z 2026-12-08 17:49:00,429   [ANKRUSDT] prob=0.4577 rsi=97.3 above_200=0 funding_z=0.00

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 24 (9918 lines) from `runs/mercury2-scan/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
