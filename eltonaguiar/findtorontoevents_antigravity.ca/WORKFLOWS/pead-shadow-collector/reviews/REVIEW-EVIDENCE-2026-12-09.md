# pead-shadow-collector - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x16, rate_limited x200 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48174052135`  conclusion: `success`  duration: `401.0s`  branch: `d126eb9bd8ae`
- workflow file: `.github/workflows/pead-shadow-collector.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 16 |
| rate_limited | 200 |
| error_line | 200 |

### http_404_410
    2026-12-03T22:21:25.3502921Z 2026-12-03 22:21:25,349 ERROR yfinance: HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: AN
    2026-12-03T22:23:29.9865121Z 2026-12-03 22:23:29,986 ERROR yfinance: HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: JN

### rate_limited
    2026-12-03T22:21:22.2938592Z 2026-12-03 22:21:22,293 WARNING alpha_engine.earnings_calendar_fetcher: Finnhub earnings history failed for AMT: HTTP Error 429: Too Many Requests
    2026-12-03T22:21:22.3386256Z 2026-12-03 22:21:22,338 WARNING alpha_engine.earnings_calendar_fetcher: Finnhub earnings calendar failed for AMT: HTTP Error 429: Too Many Requests

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 5 (4719 lines) from `runs/pead-shadow-collector/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
