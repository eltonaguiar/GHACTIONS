# audit3-ledger - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x4, http_404_410 x2

## Run under review

- run id: `48131162764`  conclusion: `success`  duration: `144.0s`  branch: `1fb2f3854445`
- workflow file: `.github/workflows/audit3-ledger.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 4 |
| http_404_410 | 2 |

### module_not_found
    2026-12-08T12:33:57.2017730Z [36;1m# tools/db_env and die with ModuleNotFoundError without it. The first[0m
    2026-12-08T12:34:53.0701463Z [36;1m# ModuleNotFoundError and `|| true` swallowed it. G8 then always reported[0m

### http_404_410
    2026-12-08T12:34:46.3087293Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: XAGUSD=F"}}}
    2026-12-08T18:32:23.4012720Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: XPDUSD=F"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 6 (1397 lines) from `runs/audit3-ledger/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
