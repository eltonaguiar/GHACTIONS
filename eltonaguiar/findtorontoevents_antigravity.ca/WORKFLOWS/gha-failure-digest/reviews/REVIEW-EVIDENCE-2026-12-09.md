# gha-failure-digest - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48156265740`  conclusion: `success`  duration: `75.0s`  branch: `3148108b5e91`
- workflow file: `.github/workflows/gha-failure-digest.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 2 |

### http_404_410
    2026-12-08T14:41:00.5199598Z - **fetch error:** gh api /repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/147499658576/logs... failed rc=1: gh: HTTP 404
    2026-12-08T20:40:41.1380324Z - **fetch error:** gh api /repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/147712535647/logs... failed rc=1: gh: HTTP 404

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 15 (2934 lines) from `runs/gha-failure-digest/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
