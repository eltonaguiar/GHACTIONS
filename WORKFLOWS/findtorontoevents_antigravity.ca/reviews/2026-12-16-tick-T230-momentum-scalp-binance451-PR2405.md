# MOMENTUM SCALP SCANNER: Binance HTTP 451 fixed in tracked-picks generator (PR #2405)

**Tick:** T230 (2026-12-16)
**Workflow:** `MOMENTUM SCALP SCANNER - Dynamic Universe Expansion`
(`.github/workflows/momentum-scanner.yml`, workflow id 281983630)
**Defect:** Run `49687342348` (schedule, 2026-12-16T00:51:25Z, `main` @ `f6ca5363c`) failed in
step **Run Tracked Picks Generator** — all 21 symbols returned HTTP 451 from `api.binance.com`.

## Evidence (verbatim runtime log lines, run 49687342348)

```
2026-12-16T01:23:57.8604915Z WARNING: BTCUSDT: 451 Client Error:  for url: https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1h&limit=300
...
2026-12-16T01:23:57.8623404Z WARNING: LTCUSDT: 451 Client Error:  for url: https://api.binance.com/api/v3/klines?symbol=LTCUSDT&interval=1h&limit=300
2026-12-16T01:23:57.8624097Z Fetched 0/21 symbols
2026-12-16T01:23:57.8624715Z WARNING: Fetched 0/21 symbols — no data fetched, exiting
2026-12-16T01:23:57.9176099Z ##[error]Process completed with exit code 1.
```

Same run, preceding step (`Run Momentum Scalp Scanner`) succeeded but logged a degraded
universe because it tries `api.binance.us` first:

```
2026-12-16T01:23:52.9545344Z   Found 6 USDT pairs with >$1M volume
2026-12-16T01:23:52.9547120Z   BUSDUSDT             +0.33% $       2.1M     0.999300
2026-12-16T01:23:52.9549481Z   ZECUSDT              -2.33% $       1.4M   620.040000
```

Run history from this workflow's own runs endpoint (`/actions/workflows/281983630/runs`):
- 49687342348 failure 2026-12-16T00:51:25Z
- 49643022357 failure 2026-12-15T20:44:13Z
- 49593728607 failure 2026-12-15T16:47:00Z
- 49544063899 success 2026-12-15T12:50:51Z

## Root cause

1. `genome/mutation_lab/generate_tracked_picks.py` hardcoded
   `BINANCE_BASE = "https://api.binance.com"` with no fallback. HTTP 451 is Binance's
   cloud-IP geo-block (same defect class as `tools/realtime_challenge.py`, fixed 2026-11-26
   in `updates/2026-11-26-realtime-challenge-451-and-superseded-run-cleanup.md`).
2. `genome/mutation_lab/momentum_scalp_scanner.py` had `api.binance.us` first in
   `BINANCE_MIRRORS`; binance.us carries a small US-only universe (6 pairs > $1M volume vs
   hundreds on the global venue), silently truncating the scan.

## Fix — PR #2405 (open, mergeable, branch `fix/momentum-tracked-picks-binance-451`)

https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2405

- `generate_tracked_picks.py`: host fallback chain
  `api.binance.com -> data-api.binance.vision -> api1.binance.com -> api3.binance.com`,
  caching the first host that answers (same pattern as `tools/realtime_challenge.py`).
- `momentum_scalp_scanner.py`: `data-api.binance.vision` first, `api.binance.us` last.
- No strategy, threshold, or output schema changes. 2 files, +40/-8 (commit `0630f7111`).

## Verification performed this tick

- `py_compile` passes for both changed files.
- Unit check with `requests.get` mocked to return HTTP 451 for `api.binance.com`:
  `fetch_klines("BTCUSDT")` called `api.binance.com` then `data-api.binance.vision`, returned
  a 3-row DataFrame, and the next symbol call went straight to the cached mirror.
- Live probe from a non-GHA host: `data-api.binance.vision` and `api.binance.com` both return
  HTTP 200 for `/api/v3/klines?symbol=BTCUSDT&interval=1h&limit=2`.
- PR readback: state OPEN, mergeable MERGEABLE, only the two intended files.

## Definition of done still pending

The fix is NOT yet merged and no green run exists after it. Done = PR #2405 merged and the
next scheduled run of `momentum-scanner.yml` logs `Fetched 21/21 symbols` (or a full-universe
`Found N USDT pairs`) and concludes success.

## What was NOT done this tick

- Did not merge PR #2405 (awaits CI + owner/seat merge).
- Did not review the other 5 failing workflows from digest #2394:
  [torontoevent.net] Spike Scanner, DNA Strategy Pipeline, ML Forward Test 1745 Models,
  Statistical Rigor Validation, Strategy Exploration.
  - Note: Statistical Rigor Validation run 49686038303 failed on real metrics
    (`returns failed statistical validation (1/4 checks)`, Sharpe -2.714, PSR 0.000) —
    a strategy-quality red, not an infra defect.
- Did not review the badge-only backlog.
