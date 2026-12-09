# ai-model-portfolios-daily - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains http_401_403 x6, http_404_410 x8, rate_limited x23, traceback x2

## Run under review

- run id: `47939493156`  conclusion: `success`  duration: `561.0s`  branch: `ed06d6199a11`
- workflow file: `.github/workflows/ai-model-portfolios-daily.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 6 |
| http_404_410 | 8 |
| rate_limited | 23 |
| traceback | 2 |

### http_401_403
    2026-12-07T23:00:45.8669719Z ##[warning]_cryptocompare_history failed for MATICUSDT: 401 Client Error: Unauthorized for url: https://min-api.cryptocompare.com/data/v2/histoday?fsym=MATIC&tsym=USD&limi
    2026-12-07T23:00:47.7420236Z ##[warning]_cryptocompare_history failed for MATICUSDT: 401 Client Error: Unauthorized for url: https://min-api.cryptocompare.com/data/v2/histoday?fsym=MATIC&tsym=USD&limi

### http_404_410
    2026-12-07T22:58:44.9937709Z ##[warning]_stooq_history failed for AGBA: 404 Client Error: Not Found for url: https://stooq.com/q/d/l/?s=agba.us&i=d
    2026-12-07T22:58:46.8336422Z ##[warning]_stooq_history failed for AGBA: 404 Client Error: Not Found for url: https://stooq.com/q/d/l/?s=agba.us&i=d

### rate_limited
    2026-12-07T22:58:38.9723444Z ##[warning]_coingecko_history failed for XRPUSDT: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3/coins/ripple/market_chart?vs_currency=usd&d
    2026-12-07T22:58:40.8426896Z ##[warning]_coingecko_history failed for SUIUSDT: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3/coins/sui/market_chart?vs_currency=usd&days

### traceback
    2026-12-03T22:58:26.2299789Z Traceback (most recent call last):
    2026-12-03T22:58:26.2834023Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 4 (1317 lines) from `runs/ai-model-portfolios-daily/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
