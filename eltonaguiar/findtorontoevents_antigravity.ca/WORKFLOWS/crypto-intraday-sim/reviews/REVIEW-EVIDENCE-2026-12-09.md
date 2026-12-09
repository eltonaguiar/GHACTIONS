# crypto-intraday-sim - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x27, http_404_410 x1, timeout x6

## Run under review

- run id: `48174016786`  conclusion: `success`  duration: `170.0s`  branch: `d126eb9bd8ae`
- workflow file: `.github/workflows/crypto-intraday-sim.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 27 |
| http_404_410 | 1 |
| timeout | 6 |

### missing_file
    2026-12-07T18:20:14.7621483Z [36;1m    except FileNotFoundError:[0m
    2026-12-07T18:43:17.2787578Z [36;1m    except FileNotFoundError:[0m

### http_404_410
    Not Found

### timeout
    2026-12-07T20:45:57.3596670Z Rebase failed or timed out, trying merge strategy...
    2026-12-07T20:51:02.4807312Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 32 (13026 lines) from `runs/crypto-intraday-sim/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
