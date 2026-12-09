# overnight-mutations - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x8 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47470436966`  conclusion: `success`  duration: `194.0s`  branch: `fc84893c410d`
- workflow file: `.github/workflows/overnight-mutations.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 8 |
| error_line | 97 |

### rate_limited
    2026-12-05T02:57:56.5432310Z 02:57:56 [WARNING] CoinGecko fallback failed for SOLUSDT: HTTP Error 429: Too Many Requests
    2026-12-05T02:58:04.5583778Z 02:58:04 [WARNING] CoinGecko fallback failed for ETHUSDT: HTTP Error 429: Too Many Requests

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (512 lines) from `runs/overnight-mutations/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
