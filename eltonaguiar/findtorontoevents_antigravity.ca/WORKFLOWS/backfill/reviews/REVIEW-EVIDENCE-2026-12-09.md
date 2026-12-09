# backfill - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains timeout x4, traceback x2

## Run under review

- run id: `48165446148`  conclusion: `success`  duration: `211.0s`  branch: `837d2e4b2b5c`
- workflow file: `.github/workflows/backfill.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 4 |
| traceback | 2 |

### timeout
    2026-12-07T16:40:50.1779314Z TimeoutError: timed out
    2026-12-07T16:40:50.1801236Z pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query (timed out)')

### traceback
    2026-12-07T16:40:50.1688114Z Traceback (most recent call last):
    2026-12-07T16:40:50.1780582Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 19 (6710 lines) from `runs/backfill/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
