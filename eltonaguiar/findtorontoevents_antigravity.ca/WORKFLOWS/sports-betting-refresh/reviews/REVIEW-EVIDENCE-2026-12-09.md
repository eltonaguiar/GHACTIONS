# sports-betting-refresh - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x11

## Run under review

- run id: `43779773270`  conclusion: `success`  duration: `60.0s`  branch: `3f6be2efabe1`
- workflow file: `.github/workflows/sports-betting-refresh.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 11 |
| error_line | 35 |

### missing_file
    2026-11-16T00:20:28.8157951Z python3: can't open file '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/live-monitor/nhl_nba_odds_fallback.py': [Errno 2] No such fil
    2026-11-16T00:20:28.8401787Z python3: can't open file '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/live-monitor/multi_source_odds_fallback.py': [Errno 2] No suc

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 4 (1138 lines) from `runs/sports-betting-refresh/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
