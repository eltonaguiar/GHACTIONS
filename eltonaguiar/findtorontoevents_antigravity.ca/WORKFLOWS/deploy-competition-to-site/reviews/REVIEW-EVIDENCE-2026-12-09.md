# deploy-competition-to-site - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x30

## Run under review

- run id: `48174689010`  conclusion: `success`  duration: `72.0s`  branch: `1bb1f634f071`
- workflow file: `.github/workflows/deploy-competition-to-site.yml`  triggers: `push, workflow_dispatch, workflow_run`  category: `main`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 30 |

### missing_file
    2026-12-07T18:48:17.8441663Z [36;1m# lftp put further below never aborts on a missing file.[0m
    2026-12-07T18:53:38.4384409Z [36;1m# lftp put further below never aborts on a missing file.[0m

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 33 (12326 lines) from `runs/deploy-competition-to-site/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
