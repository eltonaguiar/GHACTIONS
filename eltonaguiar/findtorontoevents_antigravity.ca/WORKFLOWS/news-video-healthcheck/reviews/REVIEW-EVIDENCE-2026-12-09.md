# news-video-healthcheck - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x18 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47851454656`  conclusion: `success`  duration: `47.0s`  branch: `79f1c800d14b`
- workflow file: `.github/workflows/news-video-healthcheck.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 18 |

### http_404_410
    2026-12-07T15:14:29.3853407Z   [WARN] Sky News live stream: HTTP 404
    2026-12-07T15:14:29.3853905Z   [WARN] Al Jazeera live stream: HTTP 404

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (303 lines) from `runs/news-video-healthcheck/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
