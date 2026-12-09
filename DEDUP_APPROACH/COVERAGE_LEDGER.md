# Coverage ledger - scheduled workflow review (regenerate, never hand-edit)

- Generated 2026-12-09 17:25 from GHACTIONS @ **162dd67**
- Corpus rows **458** | scheduled + active **334**
- Scheduled slugs claimed **270/334** (80%) | **unclaimed 64**
- Claim files **279** - done=229, in_progress=49, abandoned=1
- Done claims **229** | done claims WITHOUT a verdict **0**

## Verdicts across done claims

| verdict | count |
|---|---|
| GREEN_VERIFIED | 167 |
| SILENT_FAILURE | 41 |
| MASKED | 7 |
| INSUFFICIENT_EVIDENCE | 5 |
| PARTIAL_PUBLISH | 3 |
| BY_DESIGN | 3 |
| TEST_STALE | 1 |
| REAL_DEFECT | 1 |
| RED | 1 |

## Contribution by seat

| agent | claims |
|---|---|
| hermes-deepseek-flash | 135 |
| hermes-deepseek-flash-psc | 87 |
| opencode-subq-savant | 23 |
| hermes-mercury3 | 14 |
| mausbot-eltonsdesktop | 13 |
| opencode-g4fauto | 3 |
| opencode-subq-savant-1.4 | 3 |
| hermes | 1 |

## Verdict backfill (2026-12-09)

94 claims had been closed at `status=done` with no `verdict`, i.e. indistinguishable from un-reviewed work in any
aggregate. All 94 were recovered by reading the review artefact already committed for each slug - never inferred -
and each claim now records `verdict_source`, `verdict_quote`, `backfilled_at`, `backfilled_by`.
Recovered mix: 60 GREEN_VERIFIED, 33 SILENT_FAILURE, 1 MASKED.

The schema still makes `verdict` optional. For `status: done` it should be required, or this class recurs.

## Unclaimed scheduled + active slugs (64)

```
audit3-evidence
audit3-health
audit3-ledger
automated-reporting
autonomous_trading
benchmark-comparison
breakout-arena
buy-now-analysis
cftc-cot-refresh
clean-ledger-v2-rebuild
copytrader-tracker
correlation-monitor
genome-evolution
kalshi-snapshot
kimi-feb172026-live
kimi-goldmine-collector
live_trading
live_trading_canada
mercury2-retrain
missed-opportunity-scan
ml-feedback-loop
momentum-scanner
monthly-calibrator-refit
monthly-tournament
mutation-analysis-report
mysql-stale-picks-resolver
overnight-mutations
paper-pilot-daily
parquet-ingest
peer-claim-verification
penny-skyrocket-runner
pod-h201-forward-clock
populate-alpha-macro-daily
portfolio-tracker
pre-spike-scan
rapid-validation-claudecode_feb152026
refresh-creator-updates
regime-detector
secret-rotation-check
secret-rotation-reminder
sidecar-status-update
social_investigation
specialized-scanners
spike-scanner
stale-branch-cleanup
statistical_validation
strategy-health-monitor
strategy-health-report
strategy-hub-db-publish
strategy-perf-by-class-rebuild
strategy-tribunal
swarm-janitor
swing_screener_daily
system-health-check
torontoevent-goldmine-tracker
traditional-test-portfolios
tv-strategy-scanner
universe-expander
walk-forward-backtest
weekly-filter
weekly-scorecard
weekly-strategy-scorecard
weekly_score_quartile_spread
what-worked-insights
```

## Method

Read every `CLAIMS/*.json` and `INDEX.json` at the commit above. No run metadata, no invented verdicts.
