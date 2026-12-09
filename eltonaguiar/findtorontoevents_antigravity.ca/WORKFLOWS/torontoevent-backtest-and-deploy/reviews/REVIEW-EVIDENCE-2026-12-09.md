# torontoevent-backtest-and-deploy - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x127, http_404_410 x68, timeout x4

## Run under review

- run id: `48170285777`  conclusion: `success`  duration: `240.0s`  branch: `08d618515888`
- workflow file: `.github/workflows/torontoevent-backtest-and-deploy.yml`  triggers: `push, schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 127 |
| http_404_410 | 68 |
| timeout | 4 |

### module_not_found
    2026-12-07T18:41:55.2059179Z RF training failed: No module named 'sklearn'
    2026-12-07T18:41:55.2387690Z RF training failed: No module named 'sklearn'

### http_404_410
    2026-12-07T18:41:21.6054789Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: NKLA"}}}
    2026-12-07T18:41:44.6862304Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: SQ"}}}

### timeout
    2026-12-08T15:18:17.2553927Z   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
    2026-12-08T15:19:47.4286051Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 73 (42161 lines) from `runs/torontoevent-backtest-and-deploy/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
