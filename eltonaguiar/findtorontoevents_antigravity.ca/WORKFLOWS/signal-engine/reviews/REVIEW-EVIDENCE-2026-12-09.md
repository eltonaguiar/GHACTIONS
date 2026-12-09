# signal-engine - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x6, timeout x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48173952505`  conclusion: `success`  duration: `197.0s`  branch: `d126eb9bd8ae`
- workflow file: `.github/workflows/signal-engine.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 6 |
| timeout | 2 |

### rate_limited
    2026-12-07T23:42:27.4299383Z 2026-12-07 23:42:27,429 [INFO] fetch_klines(XRPUSDT,1h,250): 250 bars from binance_spot_klines:data-api
    2026-12-08T18:42:00.4297765Z 2026-12-08 18:42:00,429 [INFO] Source binance_spot_klines:api1 is geo-blocked — skipping (no breaker record)

### timeout
    2026-12-08T15:19:36.3867255Z   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
    2026-12-08T15:21:07.1473508Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 31 (19255 lines) from `runs/signal-engine/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
