# fc-crypto-pro - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x7 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48159673156`  conclusion: `success`  duration: `43.0s`  branch: `46d37601aa45`
- workflow file: `.github/workflows/fc-crypto-pro.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 7 |
| error_line | 7 |

### http_401_403
    2026-12-07T16:57:39.4137054Z   [WARN] Bybit batch fetch failed: HTTP Error 403: Forbidden
    2026-12-07T18:58:10.0624196Z   [WARN] Bybit batch fetch failed: HTTP Error 403: Forbidden

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 15 (2949 lines) from `runs/fc-crypto-pro/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
