# forward-signal-scanner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x1, timeout x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48157678394`  conclusion: `success`  duration: `965.0s`  branch: `d1675037dea0`
- workflow file: `.github/workflows/forward-signal-scanner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `SILENT_FAILURE`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 1 |
| timeout | 2 |
| error_line | 140 |

### rate_limited
    2026-12-08T18:49:39.6361803Z   ETHUSDT: ** NEW LONG @ $1,429.24 **

### timeout
    2026-12-08T19:04:19.7331131Z   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
    2026-12-08T19:05:49.9144344Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 15 (22530 lines) from `runs/forward-signal-scanner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
