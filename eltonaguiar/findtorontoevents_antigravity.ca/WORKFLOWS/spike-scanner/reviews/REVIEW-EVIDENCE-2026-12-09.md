# spike-scanner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x7 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48154074419`  conclusion: `success`  duration: `37.0s`  branch: `890555355880`
- workflow file: `.github/workflows/spike-scanner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 7 |

### http_401_403
    2026-12-07T16:29:04.8880430Z {"ok":false,"error":"Unauthorized"}Spike scan triggered
    2026-12-07T18:31:47.4923766Z {"ok":false,"error":"Unauthorized"}Spike scan triggered

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 14 (511 lines) from `runs/spike-scanner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
