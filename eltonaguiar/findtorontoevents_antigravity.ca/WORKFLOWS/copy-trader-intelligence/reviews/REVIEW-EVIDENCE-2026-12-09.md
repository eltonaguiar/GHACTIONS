# copy-trader-intelligence - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains rate_limited x200, timeout x47, traceback x5

## Run under review

- run id: `48159134342`  conclusion: `success`  duration: `1799.0s`  branch: `31b4d5d2fec0`
- workflow file: `.github/workflows/copy-trader-intelligence.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 200 |
| timeout | 47 |
| traceback | 5 |
| error_line | 200 |

### rate_limited
    2026-12-07T17:56:54.4556596Z   Analyzing whale_50M_4273roi...   [RATE] 429 - waiting 2s...[MM-REJECT] WR:91% PnL:$648,031 PF:4.2 Trades:1418 FLAT Edge:50 MM:median_hold=0.09h < 1.0h
    2026-12-07T17:57:01.6245726Z   Analyzing whale_49M_425roi...   [RATE] 429 - waiting 2s...  [RATE] 429 - waiting 3s...[MM-REJECT] WR:40% PnL:$78,392 PF:1.2 Trades:680 Pos:3 Edge:5 MM:median_hold=0.06h 

### timeout
    2026-12-07T18:04:32.5953022Z   [VARIATIONS] 28 variations | Active:28 Promoted:0 Star:0 Killed:0 | Trades:41 PnL:$16.22
    2026-12-07T19:05:23.1737182Z   [VARIATIONS] 28 variations | Active:28 Promoted:0 Star:0 Killed:0 | Trades:41 PnL:$16.22

### traceback
    2026-12-07T18:03:01.2914966Z Traceback (most recent call last):
    2026-12-07T19:03:57.2006776Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 25 (36141 lines) from `runs/copy-trader-intelligence/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
