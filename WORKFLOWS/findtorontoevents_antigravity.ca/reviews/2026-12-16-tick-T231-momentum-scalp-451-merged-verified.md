# MOMENTUM SCALP SCANNER: Binance 451 fix MERGED and verified (PR #2405 -> run 49725738149)

**Tick:** T231 (2026-12-16)
**Workflow:** `MOMENTUM SCALP SCANNER - Dynamic Universe Expansion`
(`.github/workflows/momentum-scanner.yml`, workflow id 281983630)
**Prior tick:** T230 opened PR #2405; this tick merges and verifies it.

## What changed

- PR #2405 merged as squash commit `2b64e1c4caec582d45a9b064f6727e1d7217ab8f`
  at 2026-12-16T05:20:25Z (2026-12-16 00:20:25 EST); branch deleted.
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2405
- Files: `genome/mutation_lab/generate_tracked_picks.py` (host fallback chain
  `api.binance.com -> data-api.binance.vision -> api1/api3.binance.com`, cached) and
  `genome/mutation_lab/momentum_scalp_scanner.py` (`data-api.binance.vision` first,
  `api.binance.us` last). No strategy/threshold/output changes.
- Verified `data-api.binance.vision` present on `main` file contents after merge.

## Verification run (workflow_dispatch on main)

Run `49725738149` (workflow_dispatch, created 2026-12-16T05:21:20Z = 00:21:20 EST,
`main` @ `1f11bd4f`): **completed success**, job `momentum-scan` (job id 153179694990)
all steps success including `Run Momentum Scalp Scanner`, `Run Tracked Picks Generator`,
`Check Outcomes (24h TP/SL/Expiry tracker)`, `Commit results`.

Verbatim runtime log lines (job 153179694990):

```
2026-12-16T05:22:53.7930317Z   Found 200 USDT pairs with >$1M volume
2026-12-16T05:22:53.7930834Z   TOP GAINERS (new symbols only, excluding existing universe):
2026-12-16T05:22:53.7941802Z   Scanning 39 momentum symbols...
2026-12-16T05:22:53.7966319Z   TOTAL: 42 momentum picks from 39 new symbols
2026-12-16T05:23:15.9457690Z   21 symbols x 5 strategies
2026-12-16T05:23:15.9458931Z market data: https://data-api.binance.vision (primary https://api.binance.com unreachable)
2026-12-16T05:23:15.9468598Z Fetched 21/21 symbols
```

Before the fix (run 49687342348, schedule 2026-12-16T00:51:25Z): `Found 6 USDT pairs`
(scanner on api.binance.us) and `Fetched 0/21 symbols` with HTTP 451 on every symbol,
exit code 1. After the fix: 200 pairs / 39 scanned / 21/21 symbols fetched, exit 0.

## Status

DoD met: merged + verified on a real successful run. Next scheduled run
(`41 */4 * * *` UTC, i.e. 03:41 EST) should show the same lines.
