# torontoevent-deploy-riseoftheclaw - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x22, http_404_410 x50

## Run under review

- run id: `48169834387`  conclusion: `success`  duration: `336.0s`  branch: `a6fd17b596ef`
- workflow file: `.github/workflows/torontoevent-deploy-riseoftheclaw.yml`  triggers: `push, schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 22 |
| http_404_410 | 50 |

### module_not_found
    2026-12-07T19:33:52.6212012Z   [v11.6] transaction_costs not available (using defaults): No module named 'transaction_costs'
    2026-12-07T19:35:45.7374119Z   [v11.6] transaction_costs not available (using defaults): No module named 'transaction_costs'

### http_404_410
    2026-12-07T19:33:19.3946825Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: NKLA"}}}
    2026-12-07T19:33:36.3090742Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: SQ"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 35 (186017 lines) from `runs/torontoevent-deploy-riseoftheclaw/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
