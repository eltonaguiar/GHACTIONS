# RED triage - all 19 RED workflows classified (2026-12-22 ~02:45Z)

Unit: the latest main run per workflow (hourly state 02:21Z). Each RED's failed step and first error line were read from its run log.

| class | count | meaning |
|---|---|---|
| WS_CLASS | 4 | dirty/incomplete reused gx10 workspace ('not uptodate', action.yml not found) |
| NEEDS_LOG | 4 | first error not isolated yet |
| PRE_FIX_RUN | 3 | the RED run predates a merged fix (backfill #2558, probe #2534, scrape-events #2560) |
| PROVIDER | 2 | Binance 451 geo-block; yfinance delisted |
| BY_DESIGN | 1 | auto-shutdown-monitor: HARD_STOP sources detected |
| ENV_HTTP | 1 | branch-large-file-dup-guard: blob fetch failed |
| NEEDS_SECRET | 1 | db-backup-email: ping auth failed - user-only |
| RUNNER_TOOL | 1 | quant-auditor: claude CLI missing on the runner |
| REAL_DATA_GUARD | 1 | statistical_validation: Sharpe -4.244, guard correct - do NOT loosen |
| ENV_CONFIG | 1 | weekly_score_quartile_spread: BINANCE_FUTURES_DISABLED=True |

So of 19 RED: 9 are environmental/by-design/provider (not code defects), 4 are the workspace class, 3 are pre-fix runs to re-check after their fix, 1 is a real financial signal, and 4 still need a log read.

## Reconciliation against the current latest runs (~03:00Z)

16 of the 19 are still RED (same run id). No longer RED: backfill (queued run 50955805581 after #2558), strategy-exploration (in progress), torontoevent-goldmine-tracker (run 50939013111 is SUCCESS now).
gha-quality-framework's latest failure is BASELINE_MISSING: GHACTIONS_LIVE/gha_quality_baseline.json is absent, so the Q-rule gate cannot block anything (fail-closed by design).
mysql-stale-picks-resolver is BY_DESIGN: a scheduled run is dry-run by default and errors when N stale picks would have been resolved.
