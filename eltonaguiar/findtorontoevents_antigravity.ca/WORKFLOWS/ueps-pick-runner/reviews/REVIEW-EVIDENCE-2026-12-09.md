# ueps-pick-runner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x1, rate_limited x3 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48157354112`  conclusion: `success`  duration: `756.0s`  branch: `76419b6a44f0`
- workflow file: `.github/workflows/ueps-pick-runner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 1 |
| rate_limited | 3 |

### http_401_403
    2026-12-08T12:57:52.1877056Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 584

### rate_limited
    2026-12-08T12:47:24.4301902Z 2026-12-08 12:47:24,429 INFO alpha_engine.equity_price_failover: fetch_market_cap(AVGO) <- $1480875442176 via _adapter_yfinance_marketcap
    2026-12-08T16:48:54.4302904Z 2026-12-08 16:48:54,429 INFO alpha_engine.equity_price_failover: fetch_market_cap(QCOM) <- $166462570496 via _adapter_yfinance_marketcap

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 10 (4869 lines) from `runs/ueps-pick-runner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
