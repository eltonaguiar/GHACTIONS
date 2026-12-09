# cross-aggregator - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x200

## Run under review

- run id: `48174256895`  conclusion: `success`  duration: `136.0s`  branch: `677fcef385f7`
- workflow file: `.github/workflows/cross-aggregator.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `SILENT_FAILURE`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 200 |
| error_line | 26 |

### missing_file
    2026-12-07T18:46:16.5286642Z   [WARN] Could not load /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/mercury2/data/active_picks.json: [Errno 2] No such file or dire
    2026-12-07T18:46:16.5290165Z   [WARN] Could not load /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/battleground/data/active_picks.json: [Errno 2] No such file or 

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 30 (23717 lines) from `runs/cross-aggregator/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
