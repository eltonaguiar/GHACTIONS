# academic-strategies-daily - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x3, http_401_403 x1, http_404_410 x2

## Run under review

- run id: `48068495132`  conclusion: `success`  duration: `369.0s`  branch: `2b4a2b1afc01`
- workflow file: `.github/workflows/academic-strategies-daily.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 3 |
| http_401_403 | 1 |
| http_404_410 | 2 |
| error_line | 40 |

### module_not_found
    2026-12-08T13:22:20.5574921Z 2026-12-08 13:22:20,557 [alpha_engine.eight_class_flagship_strategies] BOND flagship failed: No module named 'alpha_engine.bond_real_rate_momentum'
    2026-12-08T13:23:11.8889453Z 2026-12-08 13:23:11,888 [alpha_engine.june2026_research_candidates] MEME flagship gen failed: No module named 'alpha_engine.bond_real_rate_momentum'

### http_401_403
    2026-12-08T13:23:14.3235781Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 360

### http_404_410
    2026-12-08T13:23:05.0098799Z 2026-12-08 13:23:05,009 [yfinance] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: NKLA"}}}
    2026-12-08T13:23:05.9438461Z 2026-12-08 13:23:05,943 [yfinance] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: MULN"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 3 (952 lines) from `runs/academic-strategies-daily/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
