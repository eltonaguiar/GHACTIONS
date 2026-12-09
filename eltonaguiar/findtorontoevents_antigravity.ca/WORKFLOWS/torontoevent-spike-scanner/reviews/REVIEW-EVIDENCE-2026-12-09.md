# torontoevent-spike-scanner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x26 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48172546085`  conclusion: `success`  duration: `37.0s`  branch: `95c4a305aac6`
- workflow file: `.github/workflows/torontoevent-spike-scanner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 26 |

### http_401_403
    2026-12-07T18:35:35.0002379Z {"ok":false,"error":"Unauthorized"}Spike scan triggered on torontoevent.net
    2026-12-07T19:06:15.7123096Z {"ok":false,"error":"Unauthorized"}Spike scan triggered on torontoevent.net

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 30 (1683 lines) from `runs/torontoevent-spike-scanner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
