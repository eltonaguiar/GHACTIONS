# ops-ftp-matrix - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `45794043665`  conclusion: `success`  duration: `5.0s`  branch: `efc53ada7e26`
- workflow file: `.github/workflows/ops-ftp-matrix.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 1 |

### timeout
    2026-11-26T09:39:48.1373019Z [36;1m  elif echo "$out" | grep -qiE "timed out|timeout|refused"; then[0m

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 1 (75 lines) from `runs/ops-ftp-matrix/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
