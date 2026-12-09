# The auth/403 class is a geo-block, and the documented remedy is unwired - 2026-12-09

120 `http_401_403` findings, 1,375 marker occurrences across 22 workflows. The status code says "auth", but the
logs say something else, and the difference changes the fix completely.

## What the log actually says

From `alpha-engine-fast` (run 47875835907, and repeated in 47888626713, 47908774147):

```
Binance Futures geo-blocked (HTTP 451) on /fapi/v1/openInterest — using Bybit for the rest of this run
Bybit unreachable from this host (HTTP 403) on /v5/market/open-interest — no derivatives fallback for the rest
  of this run (set COINALYZE_API_KEY to get ...)
```

From `coinglass-scanner` (run 47880566948):

```
Binance probe failed for BTCUSDT, skipping remaining endpoints
WARNING GET https://api.bybit.com/v5/market/account-ratio returned 403 (no retry) — Forbidden
```

Both derivatives sources refuse **GitHub-hosted runners**: Binance Futures answers 451 (Unavailable For Legal
Reasons - a jurisdiction block) and Bybit answers 403. Verified from a Canadian host, `api.bybit.com/v5/market/
tickers` and `instruments-info` both return **200**, so this is not a bad key or a bad path. It is the runner.

No credential fixes a 451.

## The documented remedy does not exist in CI

The log itself recommends `set COINALYZE_API_KEY`. Checking all 421 workflows: **zero** reference any
`COINALYZE*` variable. So the escape hatch the code suggests cannot work - even if the secret were created in the
repository, no workflow passes it to the process.

`alpha_engine/api_failover.py` is imported by 51 Python modules and reached by **87 workflows**; none of them wire
the key.

## What this costs

Every derivatives leg - open interest, account ratio, funding history - silently returns nothing from CI, in 22
workflows, while the runs stay green. That is the same silent-failure shape as the rest of this corpus, but the
cause is environmental rather than a bug in the fetch code.

## Fix, in order of effort

1. **Wire what already exists.** Add `COINALYZE_API_KEY: ${{ secrets.COINALYZE_API_KEY }}` to the env of the
   workflows that need derivatives (`alpha-engine-fast`, `alpha-engine-live`, `coinglass-scanner`,
   `baby-strat-forward-paper`, `analyst-tracker`). Costs nothing if the secret is unset; makes the documented
   remedy real the moment it is set. This is the one-line-per-workflow fix and the only reason the message is
   currently a lie.
2. **Or drop the derivative legs from CI** and mark them forward-only, so a missing source is visible in the
   artifact rather than only in the log.
3. **Do not** add retries or rotate keys - neither changes a 451 or a 403.

## Method

Findings from the tracker's `http_401_403` rows; the response bodies and the surrounding lines come from the
retained gzip logs in `runs/<slug>/logs/`. Endpoint liveness was re-measured from a non-blocked host to separate
"the runner is blocked" from "the endpoint is dead".

