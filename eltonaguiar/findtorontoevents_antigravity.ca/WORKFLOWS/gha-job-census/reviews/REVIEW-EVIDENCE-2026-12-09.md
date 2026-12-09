# gha-job-census - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x4 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48168564354`  conclusion: `success`  duration: `52.0s`  branch: `5447355e2637`
- workflow file: `.github/workflows/gha-job-census.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 4 |
| error_line | 1 |

### http_404_410
    2026-12-08T21:00:32.2842331Z test_every_repo_unreadable_is_a_usage_error_not_an_empty_census (__main__.CrossRepoTests.test_every_repo_unreadable_is_a_usage_error_not_an_empty_census) ... warning: skip
    2026-12-08T21:00:32.2864009Z test_tolerate_records_the_skipped_repo_instead_of_dropping_it (__main__.CrossRepoTests.test_tolerate_records_the_skipped_repo_instead_of_dropping_it) ... warning: skipped 

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (940 lines) from `runs/gha-job-census/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
