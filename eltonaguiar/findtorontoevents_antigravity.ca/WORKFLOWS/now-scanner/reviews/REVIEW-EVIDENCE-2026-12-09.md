# now-scanner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x4, http_401_403 x3, timeout x54

## Run under review

- run id: `48173457753`  conclusion: `success`  duration: `242.0s`  branch: `016da824928f`
- workflow file: `.github/workflows/now-scanner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 4 |
| http_401_403 | 3 |
| timeout | 54 |

### module_not_found
    2026-12-07T20:41:41.7257508Z Discord notify failed (non-fatal): No module named 'requests'
    2026-12-08T16:41:30.8803680Z Discord notify failed (non-fatal): No module named 'requests'

### http_401_403
    2026-12-08T13:16:38.0541114Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 2C7
    2026-12-08T13:40:44.3479900Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 5C9

### timeout
    2026-12-07T18:40:35.4737767Z 2026-12-07 18:40:35,473 [WARNING]   KILLED strategy 'st_atr_vol_breakout': WR=3.7% after 2084 picks
    2026-12-07T18:40:35.4743740Z 2026-12-07 18:40:35,473 [WARNING]   KILLED strategy 'st_fear_greed_contrarian': WR=3.2% after 29268 picks

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 32 (26861 lines) from `runs/now-scanner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
