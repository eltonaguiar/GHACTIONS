# backtest-and-deploy - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x4, http_401_403 x2, http_404_410 x14

## Run under review

- run id: `48168663446`  conclusion: `success`  duration: `395.0s`  branch: `fa41a9590ce2`
- workflow file: `.github/workflows/backtest-and-deploy.yml`  triggers: `push, schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 4 |
| http_401_403 | 2 |
| http_404_410 | 14 |

### module_not_found
    2026-12-07T16:59:29.2266813Z   [v11.6] transaction_costs not available (using defaults): No module named 'transaction_costs'
    2026-12-08T14:59:20.3767096Z   [v11.6] transaction_costs not available (using defaults): No module named 'transaction_costs'

### http_401_403
    2026-12-08T21:32:38.6994818Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 3C0
    2026-12-08T21:32:38.6994701Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 3C0

### http_404_410
    2026-12-07T16:59:03.7283711Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: NKLA"}}}
    2026-12-07T16:59:18.6022905Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: SQ"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 10 (8110 lines) from `runs/backtest-and-deploy/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
