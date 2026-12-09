# analyst-tracker - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x200, http_404_410 x7, rate_limited x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48166004171`  conclusion: `success`  duration: `167.0s`  branch: `293408635f39`
- workflow file: `.github/workflows/analyst-tracker.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 200 |
| http_404_410 | 7 |
| rate_limited | 2 |
| error_line | 200 |

### http_401_403
    2026-12-07T20:20:21.7426889Z   CryptoPanic RSS: HTTP 403
    2026-12-07T20:20:21.7433507Z   Pushshift error for r/BitcoinMarkets: 403 Client Error: Forbidden for url: https://api.pullpush.io/reddit/search/submission?subreddit=BitcoinMarkets&since=1796588420&siz

### http_404_410
    2026-12-08T08:23:25.5944854Z   CryptoPanic RSS: HTTP 410
    2026-12-08T08:23:25.5944849Z   CryptoPanic RSS: HTTP 410

### rate_limited
    2026-12-08T20:32:33.2671480Z Sent 3154116608 of 5008428536 (63.0%), 429.5 MBs/sec

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 58 (25427 lines) from `runs/analyst-tracker/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
