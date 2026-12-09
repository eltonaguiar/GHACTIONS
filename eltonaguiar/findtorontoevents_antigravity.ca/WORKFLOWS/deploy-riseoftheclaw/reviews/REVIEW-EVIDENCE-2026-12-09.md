# deploy-riseoftheclaw - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x25, http_404_410 x58, rate_limited x29, timeout x2

## Run under review

- run id: `48173601684`  conclusion: `success`  duration: `250.0s`  branch: `016da824928f`
- workflow file: `.github/workflows/deploy-riseoftheclaw.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 25 |
| http_404_410 | 58 |
| rate_limited | 29 |
| timeout | 2 |
| error_line | 59 |

### module_not_found
    2026-12-07T18:18:08.7125034Z   [v11.6] transaction_costs not available (using defaults): No module named 'transaction_costs'
    2026-12-07T18:55:44.7737317Z   [v11.6] transaction_costs not available (using defaults): No module named 'transaction_costs'

### http_404_410
    2026-12-07T18:17:35.1776162Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: NKLA"}}}
    2026-12-07T18:17:57.0449550Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: SQ"}}}

### rate_limited
    2026-12-07T18:19:43.5033347Z [36;1m  # On API error (e.g. 403 rate limit / 5xx) gh prints the JSON error body[0m
    2026-12-07T18:57:07.9743923Z [36;1m  # On API error (e.g. 403 rate limit / 5xx) gh prints the JSON error body[0m

### timeout
    2026-12-08T15:18:20.3067160Z   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
    2026-12-08T15:19:50.4598725Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 32 (302583 lines) from `runs/deploy-riseoftheclaw/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
