# Badge batch 147 - worldclass-pipeline

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52610194500](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52610194500) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52610194500/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Runs the world-class algorithm pipeline: regime detection, WorldQuant alphas, signal bundles and intelligence (Sprint 1+2), with optional enrichment steps that are allowed to fail.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-29T20:54:15.1040175Z WORLD-CLASS ALGORITHM PIPELINE COMPLETE
2026-12-29T20:54:15.1041769Z Regime Detection: success
2026-12-29T20:54:15.1042557Z WorldQuant Alphas: success
2026-12-29T20:54:15.1043215Z Signal Bundles: success
2026-12-29T20:54:15.1043829Z Intelligence (Sprint 1+2): success
2026-12-29T20:53:37.8767327Z 2026-12-29 20:53:37 [finbert_sentiment] WARNING: No Finnhub API key — set FINNHUB env variable
2026-12-29T20:53:58.2271799Z ##[warning]skipping ETH: no contract address configured (placeholder '0x...') - nothing to measure
```

## Caveat

All four core stages reported success, but the optional enrichments are degraded: finbert has no Finnhub key, congressional tracker got HTTP 403 from the house-stock-watcher S3 bucket, ETH on-chain is skipped, and the bundle is runner-local (`written=0 skipped=1`, no push).

## What the next run must show

The same four `success` stage lines plus non-warning enrichment output (a Finnhub key wired, the congressional source answering) and a persisted bundle.
