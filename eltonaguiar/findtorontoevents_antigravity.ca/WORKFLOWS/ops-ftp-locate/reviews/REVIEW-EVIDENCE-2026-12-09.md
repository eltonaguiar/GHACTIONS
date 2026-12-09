# ops-ftp-locate - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x2

## Run under review

- run id: `45795145735`  conclusion: `success`  duration: `229.0s`  branch: `0b41c4f0d93c`
- workflow file: `.github/workflows/ops-ftp-locate.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 2 |

### missing_file
    2026-11-26T09:46:57.9513856Z find: Access failed: 550 Can't change directory to /findtorontoevents.ca/3: No such file or directory
    2026-11-26T09:46:57.9515064Z find: Access failed: 550 Can't change directory to /findtorontoevents.ca/-name: No such file or directory

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (122 lines) from `runs/ops-ftp-locate/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
