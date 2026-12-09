# dispatch-registry-changed - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x4 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48157061140`  conclusion: `success`  duration: `9.0s`  branch: `209f4a774a4f`
- workflow file: `.github/workflows/dispatch-registry-changed.yml`  triggers: `push`  category: `main`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 4 |

### rate_limited
    2026-12-08T19:38:25.2859986Z [36;1m# 204 is the only success. 5xx/429/connection failures are worth a[0m
    2026-12-08T19:38:25.2880914Z [36;1m    5*|429|000) sleep $((attempt == 1 ? 5 : 15)) ;;[0m

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 3 (236 lines) from `runs/dispatch-registry-changed/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
