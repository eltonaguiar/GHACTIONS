# actions-failure-guardian - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x8, timeout x4 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48169924693`  conclusion: `success`  duration: `155.0s`  branch: `c67a13efa5e4`
- workflow file: `.github/workflows/actions-failure-guardian.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 8 |
| timeout | 4 |

### rate_limited
    2026-12-08T07:24:33.1060982Z ##[warning]guardian: GitHub REST rate limit hit — skipping this cycle
    2026-12-08T07:24:33.1068597Z ##[warning]guardian: GitHub REST rate limit hit (workflows) — skipping this cycle

### timeout
    2026-12-08T18:56:41.7036815Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T19:02:45.6408157Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 31 (64760 lines) from `runs/actions-failure-guardian/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
