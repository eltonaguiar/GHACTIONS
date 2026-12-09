# social-prediction-tracker - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x200, http_404_410 x8 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48159428565`  conclusion: `success`  duration: `397.0s`  branch: `94791e4fa980`
- workflow file: `.github/workflows/social-prediction-tracker.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 200 |
| http_404_410 | 8 |
| error_line | 200 |

### http_401_403
    2026-12-07T16:58:16.5830394Z   CryptoPanic RSS: HTTP 403
    2026-12-07T16:58:21.0751390Z   Pushshift error for r/BitcoinMarkets: 403 Client Error: Forbidden for url: https://api.pullpush.io/reddit/search/submission?subreddit=BitcoinMarkets&since=1796576296&siz

### http_404_410
    2026-12-08T13:01:14.7210697Z   CryptoPanic RSS: HTTP 410
    2026-12-08T12:58:15.4429282Z   CryptoPanic RSS: HTTP 410

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 15 (18827 lines) from `runs/social-prediction-tracker/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
