# genome-daily-pipeline - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded failure; failed steps: ['strategy-permutation / Install dependencies -> failure']

## Run under review

- run id: `48168663555`  conclusion: `failure`  duration: `111.0s`  branch: `fa41a9590ce2`
- workflow file: `.github/workflows/genome-daily-pipeline.yml`  triggers: `push, schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `RED`

## What the conclusion says vs what the log shows

The conclusion is `failure`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 9 |
| http_401_403 | 36 |
| rate_limited | 88 |
| timeout | 2 |
| error_line | 16 |

### missing_file
    2026-12-07T15:36:13.8627240Z   [ERR] Error saving picks: [Errno 2] No such file or directory: ''
    2026-12-07T15:37:39.0030332Z python: can't open file '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/genome/dna_macd_mutations.py': [Errno 2] No such file or direc

### http_401_403
    2026-12-07T15:15:58.3128853Z [WARN] BTC/USDT 1h via bybit failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403 Forbidden {
    2026-12-07T15:15:58.3130639Z [WARN] BTC/USDT 4h via bybit failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403 Forbidden {

### rate_limited
    2026-12-07T15:18:53.4463809Z 2026-12-07 15:18:53,429 - DNAEngine - INFO - Created offspring: combo_28c3d38ec7ad from 2 parents using consensus_75 logic
    2026-12-07T15:18:53.4465241Z 2026-12-07 15:18:53,429 - DNAEngine - INFO - Created offspring: combo_df03724f1969 from 2 parents using and logic

### timeout
    2026-12-08T15:33:30.7133866Z   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
    2026-12-08T15:35:00.8657891Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## Failed steps

- strategy-permutation / Install dependencies -> failure

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 49 (100699 lines) from `runs/genome-daily-pipeline/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
