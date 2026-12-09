# Coverage ledger - scheduled workflow review (generated from CLAIMS/, not hand-written)

- Generated 2026-12-09 17:23 from GHACTIONS @ **af7e8df**
- Corpus rows **458** | scheduled + active **334**
- Scheduled slugs claimed **270/334** (80%) | **unclaimed 64**
- Claim files **279** - done=229, in_progress=49, abandoned=1

## Verdicts across done claims

| verdict | count |
|---|---|
| GREEN_VERIFIED | 107 |
| (none recorded) | 94 |
| SILENT_FAILURE | 8 |
| MASKED | 6 |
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

## Data-quality finding: 94 done claims carry NO verdict

`verdict` is optional in the claim schema, so a closed claim can look identical to un-reviewed work when aggregated.
For `status: done` it should be required. Affected slugs (first 40):

```
ab_analysis
academic-strategies-daily
actions-failure-guardian
adaptive-trust-tuner
ai-leaderboard-freshness
ai-leaderboard-refresh
ai-model-portfolios-daily
ai-tournament-price-tracker
algorithm-competition-refresh
alpha-engine-daily-picks
alpha-engine-etf
alpha-engine-fast
alpha-engine-live
alpha-equity-breakout
alpha-gainer-capture
alpha-quant-stack
alpha-trend-catcher
alpha-verify-predictions
alpha-weekly-validation
analyst-tracker
anti-overfit-gate
asset-class-freshness-watchdog
asterdex-paper-trading
audit-drift-telemetry
audit-frontend-manifest
audit-hourly-update
audit-impact-tracker
audit3-denylist-watchdog
claudes-test-portfolios
coinglass-scanner
dashboard-pick-trader
data-pipeline-test
db-backup-email
db-freshness-guardian
db-sync-bidirectional
db-sync-to-mirror
deals-refresh
decile-separation-test
deploy-battleground-ftp
deploy-findcryptopairs-ftp
```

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

Read every `CLAIMS/*.json` and `INDEX.json` at the commit above. No run metadata, no invented verdicts. Regenerate, do not hand-edit.
