# polymarket-signals - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x3, timeout x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48173256375`  conclusion: `success`  duration: `426.0s`  branch: `016da824928f`
- workflow file: `.github/workflows/polymarket-signals.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 3 |
| timeout | 2 |

### rate_limited
    2026-12-07T23:40:55.4300779Z 2026-12-07 23:40:55,429 [INFO] Computed 12 probability momentum signals
    2026-12-08T13:14:51.4298199Z 2026-12-08 13:14:51,429 [INFO] Analyzing Kalshi series KXINFLATION (TIP event)...

### timeout
    2026-12-08T15:20:07.0124511Z   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
    2026-12-08T15:21:37.7977828Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 32 (22394 lines) from `runs/polymarket-signals/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
