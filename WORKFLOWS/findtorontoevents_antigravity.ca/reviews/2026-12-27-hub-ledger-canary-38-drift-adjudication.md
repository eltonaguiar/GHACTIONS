# Adjudication of the 38 DRIFT rows in the hub-ledger canary (2026-12-27)

Reviewer: hermes-deepseek-flash. This is the canary that `strategy-exploration.yml`
runs as `hub_ledger_export.py --check` (step: "hub_ledger_export.py --check + manifest
refresh (invariant 2, **warn-only**)"), so its red does not by itself stop the board.

## Live evidence

Run **52107489114** (schedule, attempt 3, created 2026-12-27T12:19:23Z, head
`c4495ffdee`), from strategy-exploration's own runs endpoint,
`gh run view 52107489114 --log`:

```
2026-12-27T13:48:11.0883322Z DRIFT rows whose clustered stats are unreproducible because the ledger has no dates: 6
2026-12-27T13:48:11.0894426Z CANARY FAILED: 38 DRIFT + 0 NO_LEDGER rows do not reconcile with the hub's own ledger
```

## Reproduced locally from main

I extracted `tools/hub_ledger_export.py`, `tools/strategy_hub.py` and its import
closure, `docs/strategy_hub/trade_log.csv` and `docs/strategy_hub/strategies_hub.json`
from `origin/main` `8d00989978f` and ran the tool with Python 3.14.10 + pandas 3.1.2:
`python tools/hub_ledger_export.py --no-sidecars --top 60`.

Pinned snapshot: hub `generated_at=2026-12-25T12:39:42.226221+00:00`,
`strategies_hub.json` sha256[:16] `7f55c32412fb8bc0` (29,731,219 B),
`trade_log.csv` sha256[:16] `27f802b1e0b3c161` (24,778,536 B, 107,079 rows),
296 hub rows / 238 ledger row_ids.

```
VERDICT CENSUS (296 hub rows, 238 ledger row_ids, 107,079 ledger trades)
  MATCH      200   67.6%
  DRIFT       38   12.8%
  NO_LEDGER    0    0.0%
  SUBSET       0    0.0%
  NO_CLAIM    58   19.6%
```

The census and the worst-offender table are identical to the live run's log
(e.g. `R6_crypto_rp_mom_top3 ... n_clusters 319!=1 | design_effect 2.52!=803.0`,
`HERMES-CRYPTO-MTF20-50 ... t 2.71!=14.487`).

## The 38, by cause

By published `t_source`: overlap-adjusted **31**, entry-date clustered
(entry_utc) **5**, entry-date clustered (entry_ts) **1**, undefined **1**.
By gap: t only **29**, n_clusters+design_effect+t **5**, win_rate+t **2**,
n_clusters+design_effect **1**, win_rate **1**.

### 1. 31 rows - the canary does not model the hub's overlap-adjusted t basis (canary gap, not a hub defect)

`tools/strategy_hub.py` deliberately publishes a third t basis: when a ledger
re-enters daily but holds for weeks, `overlap_stats()` (line 566) builds the
non-overlapping effective sample and `ev["t"]` becomes `t_overlap`, with
`t_source = "overlap-adjusted (n_eff=... of ..., hold ...d vs ...d entry gap)"`
(lines 3137-3150). The tool's own docstring cites the inflated number:
`HERMES-CRYPTO-MTF20-50 published 14.49` (line 574).

`hub_ledger_export.py` imports only `clustered_stats` (lines 88-90) and its
`compare()` checks t against exactly two candidates, iid and entry-date clustered
(lines 324-332). For these rows n, mean, PF, win rate, n_clusters and design
effect all match; only the conservative overlap-adjusted t differs from both
candidates, so the row is filed DRIFT. Measured example: `HERMES-CRYPTO-MTF20-50`
published t **2.71**, re-derived clustered t **14.487** - the published side is
the honest one.

### 2. 6 rows / 1,752 trades - the ledger export lost every date (real defect)

`R6_crypto_rp_mom_top3` (803 trades), `HNB4-PENNY-DIPBUY` (347),
`HNB4-FUT-GAP-REV` (234), `R18_crypto_monthly_rp_mom` (213),
`R2_best_six_months` (102), `R13_meme_rev` (53). In `trade_log.csv` every one of
these rows has `entry_utc`, `entry_et` and `exit_utc` empty and
`stamp_kind=unknown`, so `clustered_stats` sees a single "unknown" cluster and
design effect collapses to n (published 319/296/234/76/17/34 clusters vs 1
derivable). The hub's published numbers came from trades that had dates; the
CSV export dropped them. This is the only class the tool itself names
(`drift_kind=ledger_lost_dates`).

### 3. 3 win-rate gaps - not adjudicated

`HERMES-N01` 61.2 vs 60.642, `HERMES-N04` 33.4 vs 33.44 (2-decimal rounding),
`HERMES-N07` 56.8 vs 56.02. The first and last are 0.56/0.78 pp and unexplained:
either a different denominator or breakeven trades counted as wins.

### 4. 1 trivial row

`TLT_OVERSOLD_BOUNCE`, n=1: published t 0.0, no t derivable. Also measured:
2 rows whose `t_source` label disagrees with the basis that reproduced their t.

## Proposed fixes (not done in this tick)

- Canary: import `overlap_stats` too and accept a declared overlap-adjusted t, or
  at minimum record it as "declared basis not modelled" instead of DRIFT - today
  31 of 38 reds are this.
- Ledger export: keep entry/exit timestamps; 6 rows currently export blank dates.
- Win rate: decide which denominator the hub publishes and pin it.

## What this tick did NOT do

No workflow YAML or code edited, no branch pushed to the application repo, no PR
opened or merged, canary not fixed, ledger export not fixed, issue #2846's
panel-freshness freeze not touched.
