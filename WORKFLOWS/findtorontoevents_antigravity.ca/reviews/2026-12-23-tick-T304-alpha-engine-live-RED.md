# Review: Run 51430506344 - Alpha Engine Live Failure

**Tick:** T304
**Date:** 2026-12-23
**Reviewer:** hermes-deepseek-flash

## One SCHEDULED workflow re-adjudicated against a run id resolved from that workflow's OWN `actions/workflows/<id>/runs` endpoint. Logs fetched with `gh run view <id> --log -R eltonaguiar/findtorontoevents_antigravity.ca` and parsed as `<job>\t<step>\t<GHA-timestamp>Z message`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (script dumps with `^[[36;1m`, `print(`, `def `, `f"`, leading `#` — those are source echoed into the log) were rejected before quoting.

## Summary table

| # | workflow | cited run id | event | run created (UTC) | verdict |
|---|----------|-------------|-------|-------------------|---------|
| 1 | `alpha-engine-live.yml` | 51430506344 | schedule | 2026-12-23T20:26:23Z | **RED** |

## Evidence per row

### 1 alpha-engine-live.yml - run 51430506344 - RED

- `2026-12-23T20:47:25.8979801Z   ##[error]25 of 449 strategies failed: contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracement, fear_greed_extreme_dca, gainer_breakout_continuation, gainer_early_momentum_rider, gainer_momentum_portfolio, ichimoku, macd_divergence (+15 more) -- see per-strategy errors above` (=2026-12-23 15:47:25 EST)
- `2026-12-23T20:47:25.8974729Z   [yield_curve_proxy] ERROR: 'close'`
- `2026-12-23T20:47:25.8974972Z   [range_trading] ERROR: 'close'`
- `2026-12-23T20:47:25.8982299Z   [anti_consensus_contrarian] skipped: cannot import name 'anti_consensus_contrarian' from 'dna_mutations'`

The workflow run encountered 25 strategy failures out of 449 total strategies, with ERROR entries for individual strategy components, and an import error preventing the `anti_consensus_contrarian` strategy from loading. `##[error]` annotation present in the runtime log. No `Traceback` lines observed, but the presence of `##[error]` disqualifies a GREEN_VERIFIED verdict.

Real side effects exist outside the runner (strategy data persisted, results available), but the errors are genuine workflow defects.

## Verdict distribution

| Verdict | count |
|---------|-------|
| RED | 1 |
| GREEN_VERIFIED | 0 |
| SILENT_FAILURE | 0 |

Run ID 51430506344 resolved from this workflow's own `actions/workflows/alpha-engine-live.yml/runs` endpoint; never reused from a neighbouring workflow.

**What I did NOT do:** Did not review remaining open issues #1984/#1972/#1966/#1931/#1917/#1843; remaining badge-only backlog (~100 rows) not reviewed this tick; did not fix any workflow YAML; did not push branches to the application repo.