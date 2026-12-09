# Scheduled workflows - latest live state (2026-12-09)

One batched pass: **41 API calls** for **349** scheduled workflows (runs are fetched 100 at a time, latest run kept per workflow), instead of one call each.

| Signal | Count |
|---|---|
| Scheduled workflows in corpus | 349 |
| With a main-branch run found | 221 |
| In progress at capture | 6 |
| Last run changed since corpus | 72 |

## Latest main-branch conclusion

| Conclusion | Count |
|---|---|
| success | 213 |
| none | 134 |
| failure | 2 |

## Not successful (2)

| Workflow | Conclusion | Run | At | In progress |
|---|---|---|---|---|
| `claude-gainer-tracker` | failure | 48309772019 | 2026-12-09T14:29 | - |
| `strategy-exploration` | failure | 48301777551 | 2026-12-09T12:54 | - |

## No main-branch run found (128)

Expected for several classes, not necessarily a problem:
- `pull_request`-triggered workflows: the run's head branch is the PR branch, never `main`.
- disabled workflows (no runs while disabled) and residue files not registered in Actions.
- workflows whose latest run on `main` is older than the fetched run window.
- `gh-pages`: checked 2026-12-09 - it carries no `.github/workflows` at all, so nothing runs from it.

- `ai-leaderboard-freshness` (latest on none)
- `ai-model-portfolios-daily` (latest on none)
- `ai-tournament-pipeline` (latest on none)
- `ai-tournament-price-tracker` (latest on none)
- `algorithm-competition-refresh` (latest on none)
- `alpha-engine-bond` (latest on none)
- `alpha-engine-daily-picks` (latest on none)
- `alpha-equity-breakout` (latest on none)
- `alpha-suite-daily-refresh` (latest on none)
- `alpha-weekly-validation` (latest on none)
- `anti-overfit-gate` (latest on none)
- `audit3-evidence` (latest on none)
- `audit3-health` (latest on none)
- `auto-shutdown-monitor` (latest on none)
- `automated-reporting` (latest on none)
- `backfill-features` (latest on none)
- `backtest-trades-import` (latest on none)
- `backup-verify` (latest on none)
- `battle_test` (latest on none)
- `benchmark-comparison` (latest on none)
- `beta-portfolio-refresh` (latest on none)
- `blacklist-reconciler` (latest on none)
- `branch-large-file-dup-guard` (latest on none)
- `bt-backtest-trades-sync` (latest on none)
- `bt-backtest-trades-sync-2` (latest on none)
- `cftc-cot-refresh` (latest on none)
- `daily-prices-yf-refresh` (latest on none)
- `daily-scrutiny-engine` (latest on none)
- `daily-stock-refresh` (latest on none)
- `daily_runs` (latest on none)
- `db-backup-email` (latest on none)
- `db-sync-bidirectional` (latest on none)
- `db-sync-to-mirror` (latest on none)
- `deals-refresh` (latest on none)
- `decile-separation-test` (latest on none)
- `discord-bot` (latest on none)
- `discord-heartbeat` (latest on none)
- `discord_status` (latest on none)
- `edge-decay-check` (latest on none)
- `edge-stability-daily` (latest on none)
- `edge-stability-refresh` (latest on none)
- `eq-forward-tracker` (latest on none)
- `etf-forward-tracker` (latest on none)
- `etf-trend-forward-month-end` (latest on none)
- `feature-signals-hourly` (latest on none)
- `feature-stability-check` (latest on none)
- `forward-benchmark-ledger` (latest on none)
- `forward-ledger-sync` (latest on none)
- `full-site-js-errors` (latest on none)
- `funding-rate-collector` (latest on none)
- `gate-config-emit` (latest on none)
- `genome-evolution` (latest on none)
- `gha-stale-workflows-audit` (latest on none)
- `gha-workflow-audit` (latest on none)
- `goldmine-tracker` (latest on none)
- `h004-backtest` (latest on none)
- `h103-forward-logger` (latest on none)
- `hierarchical-bayes` (latest on none)
- `hyro-bridge-regen` (latest on none)
- `incidents-enhancements-nightly` (latest on none)
- `incubator-pipeline` (latest on none)
- `index-creator-content` (latest on none)
- `insider-trades-refresh` (latest on none)
- `macd-rsi-m048-shadow-daily` (latest on none)
- `master-picks-health` (latest on none)
- `mercury2-retrain` (latest on none)
- `ml-gatekeeper-train-ab` (latest on none)
- `ml-monthly-retrain` (latest on none)
- `model-picks-emission` (latest on none)
- `money-ready-snapshot` (latest on none)
- `monthly-tournament` (latest on none)
- `mutation-analysis-report` (latest on none)
- `mutation-lifecycle-runner` (latest on none)
- `mysql-stale-picks-resolver` (latest on none)
- `news-video-healthcheck` (latest on none)
- `operator-review-today` (latest on none)
- `optimize-score-thresholds` (latest on none)
- `overnight-mutations` (latest on none)
- `pead-shadow-collector` (latest on none)
- `peer-claim-verification` (latest on none)
- `pick-funnel-nightly` (latest on none)
- `picks_dispatch` (latest on none)
- `poc-picks-checkpoint` (latest on none)
- `pod-emission-audit` (latest on none)
- `pod-h201-forward-clock` (latest on none)
- `populate-alpha-macro-daily` (latest on none)
- `prune-strategy-performance` (latest on none)
- `quant-auditor-deep-nightly` (latest on none)
- `refresh-creator-updates` (latest on none)
- `regime-detector` (latest on none)
- `research-orchestrator` (latest on none)
- `riseoftheclaw-weekly-backtest` (latest on none)
- `rsi5070-forward-snapshot` (latest on none)
- `schema-drift-audit` (latest on none)
- `scrape-events` (latest on none)
- `secret-rotation-check` (latest on none)
- `secret-rotation-reminder` (latest on none)
- `secret-scan` (latest on none)
- `send-accountability-reminders` (latest on none)
- `sign-coherence-gate` (latest on none)
- `simulation-picks-resolver` (latest on none)
- `sleeve-daily` (latest on none)
- `spy-data-refresh` (latest on none)
- `stale-branch-cleanup` (latest on none)
- `statistical_validation` (latest on none)
- `stocks-daily-stocksunify` (latest on none)
- `stocks-daily` (latest on none)
- `stocksunify2-ledger-port` (latest on none)
- `strategy-health-report` (latest on none)
- `strategy-tribunal` (latest on none)
- `swarm-janitor` (latest on none)
- `swarm-pick-review` (latest on none)
- `taste-profile-scan` (latest on none)
- `torontoevent-algorithm-refresh` (latest on none)
- `torontoevent-backtest-and-deploy-roocode` (latest on none)
- `torontoevent-goldmine-tracker` (latest on none)
- `track-quick-picks` (latest on none)
- `validate-hf-asset-class` (latest on none)
- `value_resolver_quarterly` (latest on none)
- `value_screener_weekly` (latest on none)
- `verified-pilot-daily` (latest on none)
- `walk-forward-backtest` (latest on none)
- `weekly-filter` (latest on none)
- `weekly-scorecard` (latest on none)
- `weekly-stock-simulation` (latest on none)
- `weekly-strategy-scorecard` (latest on none)
- `weekly_score_quartile_spread` (latest on none)
- `worldclass-pipeline` (latest on none)

## TODO

- [ ] **ai-leaderboard-freshness** - no main run: confirm enabled/needed
- [ ] **ai-model-portfolios-daily** - no main run: confirm enabled/needed
- [ ] **ai-tournament-pipeline** - no main run: confirm enabled/needed
- [ ] **ai-tournament-price-tracker** - no main run: confirm enabled/needed
- [ ] **algorithm-competition-refresh** - no main run: confirm enabled/needed
- [ ] **alpha-engine-bond** - no main run: confirm enabled/needed
- [ ] **alpha-engine-daily-picks** - no main run: confirm enabled/needed
- [ ] **alpha-equity-breakout** - no main run: confirm enabled/needed
- [ ] **alpha-suite-daily-refresh** - no main run: confirm enabled/needed
- [ ] **alpha-weekly-validation** - no main run: confirm enabled/needed
- [ ] **anti-overfit-gate** - no main run: confirm enabled/needed
- [ ] **audit3-evidence** - no main run: confirm enabled/needed
- [ ] **audit3-health** - no main run: confirm enabled/needed
- [ ] **auto-shutdown-monitor** - no main run: confirm enabled/needed
- [ ] **automated-reporting** - no main run: confirm enabled/needed
- [ ] **backfill-features** - no main run: confirm enabled/needed
- [ ] **backtest-trades-import** - no main run: confirm enabled/needed
- [ ] **backup-verify** - no main run: confirm enabled/needed
- [ ] **battle_test** - no main run: confirm enabled/needed
- [ ] **benchmark-comparison** - no main run: confirm enabled/needed
- [ ] **beta-portfolio-refresh** - no main run: confirm enabled/needed
- [ ] **blacklist-reconciler** - no main run: confirm enabled/needed
- [ ] **branch-large-file-dup-guard** - no main run: confirm enabled/needed
- [ ] **bt-backtest-trades-sync** - no main run: confirm enabled/needed
- [ ] **bt-backtest-trades-sync-2** - no main run: confirm enabled/needed
- [ ] **cftc-cot-refresh** - no main run: confirm enabled/needed
- [ ] **claude-gainer-tracker** - fix failing run 48309772019 (failure)
- [ ] **conviction-picks** - watch in-progress run 48342617518
- [ ] **daily-prices-yf-refresh** - no main run: confirm enabled/needed
- [ ] **daily-scrutiny-engine** - no main run: confirm enabled/needed
- [ ] **daily-stock-refresh** - no main run: confirm enabled/needed
- [ ] **daily_runs** - no main run: confirm enabled/needed
- [ ] **darwin-evolution** - watch in-progress run 48341579574
- [ ] **db-backup-email** - no main run: confirm enabled/needed
- [ ] **db-sync-bidirectional** - no main run: confirm enabled/needed
- [ ] **db-sync-to-mirror** - no main run: confirm enabled/needed
- [ ] **deals-refresh** - no main run: confirm enabled/needed
- [ ] **decile-separation-test** - no main run: confirm enabled/needed
- [ ] **deploy-riseoftheclaw** - watch in-progress run 48342246725
- [ ] **discord-bot** - no main run: confirm enabled/needed
- [ ] **discord-heartbeat** - no main run: confirm enabled/needed
- [ ] **discord_status** - no main run: confirm enabled/needed
- [ ] **edge-decay-check** - no main run: confirm enabled/needed
- [ ] **edge-stability-daily** - no main run: confirm enabled/needed
- [ ] **edge-stability-refresh** - no main run: confirm enabled/needed
- [ ] **eq-forward-tracker** - no main run: confirm enabled/needed
- [ ] **etf-forward-tracker** - no main run: confirm enabled/needed
- [ ] **etf-trend-forward-month-end** - no main run: confirm enabled/needed
- [ ] **feature-signals-hourly** - no main run: confirm enabled/needed
- [ ] **feature-stability-check** - no main run: confirm enabled/needed
- [ ] **forward-benchmark-ledger** - no main run: confirm enabled/needed
- [ ] **forward-ledger-sync** - no main run: confirm enabled/needed
- [ ] **full-site-js-errors** - no main run: confirm enabled/needed
- [ ] **funding-rate-collector** - no main run: confirm enabled/needed
- [ ] **fx-cost-overlap** - watch in-progress run 48342584690
- [ ] **gate-config-emit** - no main run: confirm enabled/needed
- [ ] **genome-evolution** - no main run: confirm enabled/needed
- [ ] **gha-stale-workflows-audit** - no main run: confirm enabled/needed
- [ ] **gha-workflow-audit** - no main run: confirm enabled/needed
- [ ] **goldmine-tracker** - no main run: confirm enabled/needed
- [ ] **h004-backtest** - no main run: confirm enabled/needed
- [ ] **h103-forward-logger** - no main run: confirm enabled/needed
- [ ] **hierarchical-bayes** - no main run: confirm enabled/needed
- [ ] **hyro-bridge-regen** - no main run: confirm enabled/needed
- [ ] **incidents-enhancements-nightly** - no main run: confirm enabled/needed
- [ ] **incubator-pipeline** - no main run: confirm enabled/needed
- [ ] **index-creator-content** - no main run: confirm enabled/needed
- [ ] **insider-trades-refresh** - no main run: confirm enabled/needed
- [ ] **macd-rsi-m048-shadow-daily** - no main run: confirm enabled/needed
- [ ] **master-picks-health** - no main run: confirm enabled/needed
- [ ] **mercury2-retrain** - no main run: confirm enabled/needed
- [ ] **ml-gatekeeper-train-ab** - no main run: confirm enabled/needed
- [ ] **ml-monthly-retrain** - no main run: confirm enabled/needed
- [ ] **model-picks-emission** - no main run: confirm enabled/needed
- [ ] **money-ready-snapshot** - no main run: confirm enabled/needed
- [ ] **monthly-tournament** - no main run: confirm enabled/needed
- [ ] **mutation-analysis-report** - no main run: confirm enabled/needed
- [ ] **mutation-lifecycle-runner** - no main run: confirm enabled/needed
- [ ] **mysql-stale-picks-resolver** - no main run: confirm enabled/needed
- [ ] **news-video-healthcheck** - no main run: confirm enabled/needed
- [ ] **operator-review-today** - no main run: confirm enabled/needed
- [ ] **optimize-score-thresholds** - no main run: confirm enabled/needed
- [ ] **overnight-mutations** - no main run: confirm enabled/needed
- [ ] **pead-shadow-collector** - no main run: confirm enabled/needed
- [ ] **peer-claim-verification** - no main run: confirm enabled/needed
- [ ] **pick-funnel-nightly** - no main run: confirm enabled/needed
- [ ] **picks_dispatch** - no main run: confirm enabled/needed
- [ ] **poc-picks-checkpoint** - no main run: confirm enabled/needed
- [ ] **pod-emission-audit** - no main run: confirm enabled/needed
- [ ] **pod-h201-forward-clock** - no main run: confirm enabled/needed
- [ ] **populate-alpha-macro-daily** - no main run: confirm enabled/needed
- [ ] **prune-strategy-performance** - no main run: confirm enabled/needed
- [ ] **qa-market-validation** - watch in-progress run 48333282685
- [ ] **quant-auditor-deep-nightly** - no main run: confirm enabled/needed
- [ ] **refresh-creator-updates** - no main run: confirm enabled/needed
- [ ] **regime-detector** - no main run: confirm enabled/needed
- [ ] **research-orchestrator** - no main run: confirm enabled/needed
- [ ] **riseoftheclaw-weekly-backtest** - no main run: confirm enabled/needed
- [ ] **rsi5070-forward-snapshot** - no main run: confirm enabled/needed
- [ ] **schema-drift-audit** - no main run: confirm enabled/needed
- [ ] **scrape-events** - no main run: confirm enabled/needed
- [ ] **secret-rotation-check** - no main run: confirm enabled/needed
- [ ] **secret-rotation-reminder** - no main run: confirm enabled/needed
- [ ] **secret-scan** - no main run: confirm enabled/needed
- [ ] **send-accountability-reminders** - no main run: confirm enabled/needed
- [ ] **sign-coherence-gate** - no main run: confirm enabled/needed
- [ ] **simulation-picks-resolver** - no main run: confirm enabled/needed
- [ ] **sleeve-daily** - no main run: confirm enabled/needed
- [ ] **spy-data-refresh** - no main run: confirm enabled/needed
- [ ] **stale-branch-cleanup** - no main run: confirm enabled/needed
- [ ] **statistical_validation** - no main run: confirm enabled/needed
- [ ] **stocks-daily-stocksunify** - no main run: confirm enabled/needed
- [ ] **stocks-daily** - no main run: confirm enabled/needed
- [ ] **stocksunify2-ledger-port** - no main run: confirm enabled/needed
- [ ] **strategy-exploration** - fix failing run 48301777551 (failure)
- [ ] **strategy-health-report** - no main run: confirm enabled/needed
- [ ] **strategy-tribunal** - no main run: confirm enabled/needed
- [ ] **swarm-janitor** - no main run: confirm enabled/needed
- [ ] **swarm-pick-review** - no main run: confirm enabled/needed
- [ ] **taste-profile-scan** - no main run: confirm enabled/needed
- [ ] **torontoevent-algorithm-refresh** - no main run: confirm enabled/needed
- [ ] **torontoevent-backtest-and-deploy-roocode** - no main run: confirm enabled/needed
- [ ] **torontoevent-backtest-and-deploy** - watch in-progress run 48342213071
- [ ] **torontoevent-goldmine-tracker** - no main run: confirm enabled/needed
- [ ] **track-quick-picks** - no main run: confirm enabled/needed
- [ ] **validate-hf-asset-class** - no main run: confirm enabled/needed
- [ ] **value_resolver_quarterly** - no main run: confirm enabled/needed
- [ ] **value_screener_weekly** - no main run: confirm enabled/needed
- [ ] **verified-pilot-daily** - no main run: confirm enabled/needed
- [ ] **walk-forward-backtest** - no main run: confirm enabled/needed
- [ ] **weekly-filter** - no main run: confirm enabled/needed
- [ ] **weekly-scorecard** - no main run: confirm enabled/needed
- [ ] **weekly-stock-simulation** - no main run: confirm enabled/needed
- [ ] **weekly-strategy-scorecard** - no main run: confirm enabled/needed
- [ ] **weekly_score_quartile_spread** - no main run: confirm enabled/needed
- [ ] **worldclass-pipeline** - no main run: confirm enabled/needed

