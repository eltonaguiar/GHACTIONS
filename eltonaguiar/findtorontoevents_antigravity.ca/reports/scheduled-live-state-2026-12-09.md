# Scheduled workflows - latest live state (2026-12-09)

One batched pass: **41 API calls** for **348** scheduled workflows (runs are fetched 100 at a time, latest run kept per workflow), instead of one call each.

| Signal | Count |
|---|---|
| Scheduled workflows in corpus | 348 |
| With a main-branch run found | 268 |
| In progress at capture | 2 |
| Last run changed since corpus | 268 |

## Latest main-branch conclusion

| Conclusion | Count |
|---|---|
| success | 262 |
| none | 82 |
| failure | 3 |
| cancelled | 1 |

## Not successful (4)

| Workflow | Conclusion | Run | At | In progress |
|---|---|---|---|---|
| `alpha-engine-fast` | failure | 48781704240 | 2026-12-11T13:27 | - |
| `continuous-improvement-monitor` | cancelled | 48782201972 | 2026-12-11T12:35 | - |
| `penny-stock-picks` | failure | 48782104616 | 2026-12-11T12:56 | - |
| `torontoevent-rapid-validation` | failure | 48797706150 | 2026-12-11T14:01 | - |

## No main-branch run found (80)

Expected for several classes, not necessarily a problem:
- `pull_request`-triggered workflows: the run's head branch is the PR branch, never `main`.
- disabled workflows (no runs while disabled) and residue files not registered in Actions.
- workflows whose latest run on `main` is older than the fetched run window.
- `gh-pages`: checked 2026-12-09 - it carries no `.github/workflows` at all, so nothing runs from it.

- `ai-model-portfolios-daily` (latest on none)
- `ai-tournament-pipeline` (latest on none)
- `ai-tournament-price-tracker` (latest on none)
- `alpha-engine-bond` (latest on none)
- `alpha-engine-daily-picks` (latest on none)
- `alpha-equity-breakout` (latest on none)
- `alpha-suite-daily-refresh` (latest on none)
- `alpha-weekly-validation` (latest on none)
- `audit3-evidence` (latest on none)
- `backup-verify` (latest on none)
- `battle_test` (latest on none)
- `beta-portfolio-refresh` (latest on none)
- `branch-large-file-dup-guard` (latest on none)
- `bt-backtest-trades-sync` (latest on none)
- `bt-backtest-trades-sync-2` (latest on none)
- `cftc-cot-refresh` (latest on none)
- `daily-miracle-scan` (latest on none)
- `daily-picks-snapshot` (latest on none)
- `daily-stock-refresh` (latest on none)
- `daily_runs` (latest on none)
- `deals-refresh` (latest on none)
- `discord-heartbeat` (latest on none)
- `discord_status` (latest on none)
- `edge-stability-daily` (latest on none)
- `edge-stability-refresh` (latest on none)
- `etf-agent` (latest on none)
- `etf-trend-forward-month-end` (latest on none)
- `feature-stability-check` (latest on none)
- `full-site-js-errors` (latest on none)
- `funding-rate-collector` (latest on none)
- `futures-agent` (latest on none)
- `genome-evolution` (latest on none)
- `growth-stock-screener-daily` (latest on none)
- `h004-backtest` (latest on none)
- `h103-forward-logger` (latest on none)
- `hc-parity` (latest on none)
- `insider-trades-refresh` (latest on none)
- `macd-rsi-m048-shadow-daily` (latest on none)
- `master-picks-health` (latest on none)
- `mercury2-retrain` (latest on none)
- `ml-gatekeeper-train-ab` (latest on none)
- `ml-monthly-retrain` (latest on none)
- `model-picks-emission` (latest on none)
- `monthly-calibrator-refit` (latest on none)
- `monthly-tournament` (latest on none)
- `mutation-analysis-report` (latest on none)
- `news-video-healthcheck` (latest on none)
- `overnight-mutations` (latest on none)
- `pead-shadow-collector` (latest on none)
- `peer-claim-verification` (latest on none)
- `penny-skyrocket-runner` (latest on none)
- `picks_dispatch` (latest on none)
- `pod-h201-forward-clock` (latest on none)
- `populate-alpha-macro-daily` (latest on none)
- `regime-detector` (latest on none)
- `research-orchestrator` (latest on none)
- `riseoftheclaw-weekly-backtest` (latest on none)
- `secret-rotation-reminder` (latest on none)
- `send-accountability-reminders` (latest on none)
- `simulation-picks-resolver` (latest on none)
- `sleeve-daily` (latest on none)
- `stale-branch-cleanup` (latest on none)
- `statistical_validation` (latest on none)
- `stocks-daily-stocksunify` (latest on none)
- `stocks-daily` (latest on none)
- `stocksunify2-ledger-port` (latest on none)
- `strategy-tribunal` (latest on none)
- `swing_screener_daily` (latest on none)
- `taste-profile-scan` (latest on none)
- `torontoevent-backtest-and-deploy-roocode` (latest on none)
- `track-quick-picks` (latest on none)
- `value_resolver_quarterly` (latest on none)
- `value_screener_weekly` (latest on none)
- `walk-forward-backtest` (latest on none)
- `weekly-filter` (latest on none)
- `weekly-scorecard` (latest on none)
- `weekly-stock-simulation` (latest on none)
- `weekly-strategy-scorecard` (latest on none)
- `weekly_score_quartile_spread` (latest on none)
- `worldclass-pipeline` (latest on none)

## TODO

- [ ] **2hour_challenge** - watch in-progress run 48781823674
- [ ] **ai-model-portfolios-daily** - no main run: confirm enabled/needed
- [ ] **ai-tournament-pipeline** - no main run: confirm enabled/needed
- [ ] **ai-tournament-price-tracker** - no main run: confirm enabled/needed
- [ ] **alpha-engine-bond** - no main run: confirm enabled/needed
- [ ] **alpha-engine-daily-picks** - no main run: confirm enabled/needed
- [ ] **alpha-engine-fast** - fix failing run 48781704240 (failure)
- [ ] **alpha-equity-breakout** - no main run: confirm enabled/needed
- [ ] **alpha-suite-daily-refresh** - no main run: confirm enabled/needed
- [ ] **alpha-weekly-validation** - no main run: confirm enabled/needed
- [ ] **audit3-evidence** - no main run: confirm enabled/needed
- [ ] **backup-verify** - no main run: confirm enabled/needed
- [ ] **battle_test** - no main run: confirm enabled/needed
- [ ] **beta-portfolio-refresh** - no main run: confirm enabled/needed
- [ ] **branch-large-file-dup-guard** - no main run: confirm enabled/needed
- [ ] **bt-backtest-trades-sync** - no main run: confirm enabled/needed
- [ ] **bt-backtest-trades-sync-2** - no main run: confirm enabled/needed
- [ ] **cftc-cot-refresh** - no main run: confirm enabled/needed
- [ ] **daily-miracle-scan** - no main run: confirm enabled/needed
- [ ] **daily-picks-snapshot** - no main run: confirm enabled/needed
- [ ] **daily-stock-refresh** - no main run: confirm enabled/needed
- [ ] **daily_runs** - no main run: confirm enabled/needed
- [ ] **deals-refresh** - no main run: confirm enabled/needed
- [ ] **discord-heartbeat** - no main run: confirm enabled/needed
- [ ] **discord_status** - no main run: confirm enabled/needed
- [ ] **edge-stability-daily** - no main run: confirm enabled/needed
- [ ] **edge-stability-refresh** - no main run: confirm enabled/needed
- [ ] **etf-agent** - no main run: confirm enabled/needed
- [ ] **etf-trend-forward-month-end** - no main run: confirm enabled/needed
- [ ] **feature-stability-check** - no main run: confirm enabled/needed
- [ ] **full-site-js-errors** - no main run: confirm enabled/needed
- [ ] **funding-rate-collector** - no main run: confirm enabled/needed
- [ ] **futures-agent** - no main run: confirm enabled/needed
- [ ] **fx-cost-overlap** - watch in-progress run 48797752665,48795998066
- [ ] **genome-evolution** - no main run: confirm enabled/needed
- [ ] **growth-stock-screener-daily** - no main run: confirm enabled/needed
- [ ] **h004-backtest** - no main run: confirm enabled/needed
- [ ] **h103-forward-logger** - no main run: confirm enabled/needed
- [ ] **hc-parity** - no main run: confirm enabled/needed
- [ ] **insider-trades-refresh** - no main run: confirm enabled/needed
- [ ] **macd-rsi-m048-shadow-daily** - no main run: confirm enabled/needed
- [ ] **master-picks-health** - no main run: confirm enabled/needed
- [ ] **mercury2-retrain** - no main run: confirm enabled/needed
- [ ] **ml-gatekeeper-train-ab** - no main run: confirm enabled/needed
- [ ] **ml-monthly-retrain** - no main run: confirm enabled/needed
- [ ] **model-picks-emission** - no main run: confirm enabled/needed
- [ ] **monthly-calibrator-refit** - no main run: confirm enabled/needed
- [ ] **monthly-tournament** - no main run: confirm enabled/needed
- [ ] **mutation-analysis-report** - no main run: confirm enabled/needed
- [ ] **news-video-healthcheck** - no main run: confirm enabled/needed
- [ ] **overnight-mutations** - no main run: confirm enabled/needed
- [ ] **pead-shadow-collector** - no main run: confirm enabled/needed
- [ ] **peer-claim-verification** - no main run: confirm enabled/needed
- [ ] **penny-skyrocket-runner** - no main run: confirm enabled/needed
- [ ] **penny-stock-picks** - fix failing run 48782104616 (failure)
- [ ] **picks_dispatch** - no main run: confirm enabled/needed
- [ ] **pod-h201-forward-clock** - no main run: confirm enabled/needed
- [ ] **populate-alpha-macro-daily** - no main run: confirm enabled/needed
- [ ] **regime-detector** - no main run: confirm enabled/needed
- [ ] **research-orchestrator** - no main run: confirm enabled/needed
- [ ] **riseoftheclaw-weekly-backtest** - no main run: confirm enabled/needed
- [ ] **secret-rotation-reminder** - no main run: confirm enabled/needed
- [ ] **send-accountability-reminders** - no main run: confirm enabled/needed
- [ ] **simulation-picks-resolver** - no main run: confirm enabled/needed
- [ ] **sleeve-daily** - no main run: confirm enabled/needed
- [ ] **stale-branch-cleanup** - no main run: confirm enabled/needed
- [ ] **statistical_validation** - no main run: confirm enabled/needed
- [ ] **stocks-daily-stocksunify** - no main run: confirm enabled/needed
- [ ] **stocks-daily** - no main run: confirm enabled/needed
- [ ] **stocksunify2-ledger-port** - no main run: confirm enabled/needed
- [ ] **strategy-tribunal** - no main run: confirm enabled/needed
- [ ] **swing_screener_daily** - no main run: confirm enabled/needed
- [ ] **taste-profile-scan** - no main run: confirm enabled/needed
- [ ] **torontoevent-backtest-and-deploy-roocode** - no main run: confirm enabled/needed
- [ ] **torontoevent-rapid-validation** - fix failing run 48797706150 (failure)
- [ ] **track-quick-picks** - no main run: confirm enabled/needed
- [ ] **value_resolver_quarterly** - no main run: confirm enabled/needed
- [ ] **value_screener_weekly** - no main run: confirm enabled/needed
- [ ] **walk-forward-backtest** - no main run: confirm enabled/needed
- [ ] **weekly-filter** - no main run: confirm enabled/needed
- [ ] **weekly-scorecard** - no main run: confirm enabled/needed
- [ ] **weekly-stock-simulation** - no main run: confirm enabled/needed
- [ ] **weekly-strategy-scorecard** - no main run: confirm enabled/needed
- [ ] **weekly_score_quartile_spread** - no main run: confirm enabled/needed
- [ ] **worldclass-pipeline** - no main run: confirm enabled/needed

