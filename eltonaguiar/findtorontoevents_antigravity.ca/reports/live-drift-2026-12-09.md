# Live run drift - 2026-12-09

Checked **418** workflows with one `runs?per_page=1` call each.
- Last run unchanged: **150**
- Last run moved: **268**
- ... failure -> success (recovered): **245**
- ... success -> failure (regressed): **0**
- Not in Actions (residue): **26**

Runs are read from **branch main only**. Reading the latest run from any branch
made 250 workflows look regressed on 2026-12-09 when every one of those runs was
on a single PR branch (`fix/ml-retrain-requirements-pin`) - the same bug #1664 fixed
in the repo census. Verdicts are NOT auto-changed: a verdict needs a review, not a badge.

## Recovered (were red, now green - verdict still needs re-review)

- `ab_analysis`
- `academic-strategies-daily`
- `ai-leaderboard-freshness`
- `ai-model-portfolios-daily`
- `ai-tournament-price-tracker`
- `alpha-engine-daily-picks`
- `alpha-engine-etf`
- `alpha-engine-live`
- `alpha-equity-breakout`
- `alpha-trend-catcher`
- `alpha-verify-predictions`
- `alpha-weekly-validation`
- `anti-overfit-gate`
- `asset-class-freshness-watchdog`
- `audit-drift-telemetry`
- `audit-frontend-manifest`
- `audit-impact-tracker`
- `audit3-evidence`
- `audit3-health`
- `audit3-ledger`
- `auto-shutdown-monitor`
- `automated-reporting`
- `autonomous_trading`
- `backfill`
- `backfill-features`
- `backtest-and-deploy`
- `backtest-trades-import`
- `backup-verify`
- `benchmark-comparison`
- `bestiejob-page-qa`
- `beta-portfolio-refresh`
- `blacklist-reconciler`
- `bond-agent`
- `bt-backtest-trades-sync`
- `buy-now-analysis`
- `cftc-cot-refresh`
- `check-streamer-status`
- `ci`
- `claude-gainer-tracker`
- `clean-ledger-v2-rebuild`
- `commodities-agent`
- `continuous-improvement-monitor`
- `copytrader-tracker`
- `correlation-monitor`
- `cross-db-audit`
- `crypto-ohlcv-refresh`
- `crypto-smart-picks`
- `crypto-test-portfolios`
- `daily-feed-summary`
- `daily-miracle-scan`
- `daily-picks-snapshot`
- `daily-prices-yf-refresh`
- `daily-scrutiny-engine`
- `daily-top-picks-filter`
- `daily_runs`
- `data-pipeline-test`
- `db-backup-email`
- `db-sync-bidirectional`
- `db-sync-to-mirror`
- `deals-refresh`
- `decile-separation-test`
- `deploy-alpha-dashboard`
- `deploy-fc-frontend`
- `deploy-friendtracker`
- `deploy-fte-events-json`
- `deploy-fte-index`
- `deploy-fte-integrations`
- `deploy-vetted-picks`
- `dna-mutation-cycle`
- `dna_strategy_pipeline`
- `dxy-state-update`
- `dynamic-alpha-engine`
- `dynamic-universe`
- `edge-decay-check`
- `edge-stability-daily`
- `edge-stability-refresh`
- `eq-forward-tracker`
- `equities-agent`
- `etf-agent`
- `etf-bond-scanner`
- `etf-forward-tracker`
- `etf-trend-forward-month-end`
- `fc-crypto-pro`
- `feature-signals-hourly`
- `feature-stability-check`
- `fix-battleground`
- `forex-agent`
- `forex-smart-picks`
- `forward-benchmark-ledger`
- `forward-ledger-sync`
- `forward-observations-ingest`
- `forward-signal-scanner`
- `forward-test-new-strategies`
- `forward_test`
- `fred-macro-refresh`
- `full-site-js-errors`
- `funding-rate-collector`
- `futures-agent`
- `fx-cost-overlap`
- `gate-config-emit`
- `genome-evolution`
- `gha-failure-digest`
- `gha-health-audit`
- `gha-job-census`
- `gha-quality-framework`
- `gha-queue-audit`
- `gha-skipped-run-gate`
- `gha-stale-workflows-audit`
- `gha-summary-report`
- `gha-workflow-audit`
- `gha-workflow-census`
- `goldmine-tracker`
- `growth-stock-screener-daily`
- `guard-ops-workflows`
- `h004-backtest`
- `h103-forward-logger`
- `hierarchical-bayes`
- `hoffman-tracker`
- `honest-kill-switch`
- `hypothesis-registry-guard`
- `hyro-bridge-regen`
- `incidents-enhancements-nightly`
- `incubator-pipeline`
- `incubator-strategies`
- `index-creator-content`
- `insider-trades-refresh`
- `kalshi-snapshot`
- `kimi-feb172026-live`
- `kimi-fetch-movies`
- `kimi-goldmine-collector`
- `live_spike_trading`
- `live_trading`
- `live_trading_canada`
- `macd-rsi-m048-shadow-daily`
- `market_beating`
- `mercury2-retrain`
- `mirror-site`
- `ml-feedback-loop`
- `ml-feedback-retrain`
- `ml-forward-test`
- `ml-gatekeeper-train-ab`
- `ml-health-monitor`
- `ml-model-autotraining`
- `ml-monthly-retrain`
- `ml-staleness-watchdog`
- `ml-strategy-reviver`
- `model-picks-emission`
- `momentum-scanner`
- `money-ready-registry-gate`
- `money-ready-snapshot`
- `monthly-tournament`
- `mutation-analysis-report`
- `mutation-lifecycle-runner`
- `mysql-stale-picks-resolver`
- `news-video-healthcheck`
- `non-crypto-ab-test`
- `operator-review-today`
- `optimize-score-thresholds`
- `overnight-mutations`
- `paper-pilot-daily`
- `parquet-ingest`
- `pead-shadow-collector`
- `peer-claim-verification`
- `penny-skyrocket-runner`
- `penny-stock-picks`
- `php52-compat-lint`
- `php52-gate`
- `pick-data-quality-gate`
- `pick-funnel-nightly`
- `pick-monitor-30min`
- `picks-now-refresh`
- `pod-emission-audit`
- `pod-h201-forward-clock`
- `populate-alpha-macro-daily`
- `pre-spike-scan`
- `prediction-market-agents`
- `prereg-denominator-guard`
- `proven-strategies-scanner`
- `prune-strategy-performance`
- `quant-auditor-deep-nightly`
- `rapid-validation-claudecode_feb152026`
- `refresh-creator-updates`
- `refresh-top-movies`
- `regime-detector`
- `research-orchestrator`
- `riseoftheclaw-weekly-backtest`
- `robust-edge-miner`
- `rsi5070-forward-snapshot`
- `runner-smoke-test`
- `schema-drift-audit`
- `scrape-events`
- `sec-edgar-fetch`
- `secret-rotation-reminder`
- `self_optimizing_trading`
- `sidecar-status-update`
- `sign-coherence-gate`
- `signal_tracking`
- `simulation-picks-resolver`
- `sleeve-daily`
- `smart-money-tracker`
- `social-prediction-tracker`
- `social_investigation`
- `spy-data-refresh`
- `stale-branch-cleanup`
- `statistical_validation`
- `stock-picks-writer`
- `stocks-daily`
- `stocks-daily-stocksunify`
- `stocksunify2-ledger-port`
- `stocksunify2-pull`
- `strategy-exploration`
- `strategy-forward-tester`
- `strategy-health-monitor`
- `strategy-health-report`
- `strategy-perf-by-class-rebuild`
- `strategy-tribunal`
- `swarm-janitor`
- `swarm-pick-review`
- `swing_screener_daily`
- `system-health-check`
- `taste-profile-scan`
- `top-gainers-scan`
- `torontoevent-backtest-and-deploy`
- `torontoevent-deploy-live-monitor`
- `torontoevent-goldmine-tracker`
- `traditional-test-portfolios`
- `tv-strategy-scanner`
- `ueps-pick-runner`
- `ueps_smoke_tests`
- `universe-expander`
- `validate-hf-asset-class`
- `validation-gates`
- `value_resolver_quarterly`
- `value_screener_weekly`
- `verified-pilot-daily`
- `walk-forward-backtest`
- `walkforward-gate`
- `weekly-filter`
- `weekly-scorecard`
- `weekly-strategy-scorecard`
- `weekly_score_quartile_spread`
- `what-worked-insights`
- `worldclass-intelligence`
- `worldclass-pipeline`
- `wsl-runner-manager`

## All drift

| Workflow | Old run | Old | New run | New |
|---|---|---|---|---|
| `ab_analysis` | 48265905736 | failure | 48277590561 | success |
| `academic-strategies-daily` | 48266543530 | failure | 48068495132 | success |
| `ai-leaderboard-freshness` | 48266102901 | failure | 48231982553 | success |
| `ai-model-portfolios-daily` | 48266034056 | failure | 48181795771 | success |
| `ai-tournament-price-tracker` | 48266429182 | failure | 48189462274 | success |
| `alpha-engine-daily-picks` | 48266320466 | failure | 48174734009 | success |
| `alpha-engine-etf` | 48266518450 | failure | 48246129192 | success |
| `alpha-engine-live` | 48266213617 | failure | 48261990742 | success |
| `alpha-equity-breakout` | 48265954577 | failure | 48181497298 | success |
| `alpha-trend-catcher` | 48266146102 | failure | 48259974138 | success |
| `alpha-verify-predictions` | 48266235088 | failure | 48260308085 | success |
| `alpha-weekly-validation` | 48266104666 | failure | 47766413831 | success |
| `anti-overfit-gate` | 48266188419 | failure | 48238620926 | success |
| `asset-class-freshness-watchdog` | 48265932482 | failure | 48069154186 | success |
| `audit-drift-telemetry` | 48266520617 | failure | 48247732745 | success |
| `audit-frontend-manifest` | 48266522851 | failure | 48254202818 | success |
| `audit-impact-tracker` | 48265918727 | failure | 48243971739 | success |
| `audit3-evidence` | 48265941756 | failure | 47758436650 | success |
| `audit3-health` | 48266226869 | failure | 48236393029 | success |
| `audit3-ledger` | 48265997019 | failure | 48246103024 | success |
| `auto-shutdown-monitor` | 48266567047 | failure | 48260310391 | success |
| `automated-reporting` | 48265943562 | failure | 48264086790 | success |
| `autonomous_trading` | 48266499763 | failure | 48264155843 | success |
| `backfill` | 48266510568 | failure | 48263410312 | success |
| `backfill-features` | 48266545645 | failure | 48230600811 | success |
| `backtest-and-deploy` | 48265875707 | failure | 48248348787 | success |
| `backtest-trades-import` | 48266452459 | failure | 48234733407 | success |
| `backup-verify` | 48266440401 | failure | 45782858761 | success |
| `benchmark-comparison` | 48266470865 | failure | 48252611842 | success |
| `bestiejob-page-qa` | 48266516563 | failure | 48164839235 | success |
| `beta-portfolio-refresh` | 48266454682 | failure | 46591557410 | success |
| `blacklist-reconciler` | 48266532840 | failure | 48228893278 | success |
| `bond-agent` | 48266228292 | failure | 48077264176 | success |
| `branch-large-file-dup-guard` | 48266193824 | failure | 48213939782 | failure |
| `bt-backtest-trades-sync` | 48265985446 | failure | 47608382340 | success |
| `buy-now-analysis` | 48266365958 | failure | 48246831223 | success |
| `cftc-cot-refresh` | 48266044287 | failure | 47520692610 | success |
| `check-streamer-status` | 48266009606 | failure | 48265420769 | success |
| `ci` | 48274771156 | failure | 48277590798 | success |
| `ci-tests` | 48275134153 | None | 48277590558 | None |
| `claude-gainer-tracker` | 48266209008 | failure | 48259932906 | success |
| `clean-ledger-v2-rebuild` | 48266022687 | failure | 48242514105 | success |
| `commodities-agent` | 48266569140 | failure | 48155046669 | success |
| `conflict-marker-check` | 48276454147 | success | 48237604612 | success |
| `continuous-improvement-monitor` | 48265989572 | failure | 48260564893 | success |
| `copy-trader-intelligence` | 48265915201 | failure | 48277927931 | None |
| `copytrader-tracker` | 48266120776 | failure | 48263778721 | success |
| `correlation-monitor` | 48266514557 | failure | 48247584138 | success |
| `cross-aggregator` | 48272701664 | success | 48277634870 | success |
| `cross-db-audit` | 48266037666 | failure | 48243887877 | success |
| `crypto-ohlcv-refresh` | 48266039434 | failure | 48265668877 | success |
| `crypto-smart-picks` | 48266264052 | failure | 48263971637 | success |
| `crypto-test-portfolios` | 48266275560 | failure | 48262351033 | success |
| `daily-feed-summary` | 48265895605 | failure | 48259712578 | success |
| `daily-miracle-scan` | 48266198834 | failure | 48183150280 | success |
| `daily-picks-snapshot` | 48266498239 | failure | 48173484452 | success |
| `daily-prices-yf-refresh` | 48266108373 | failure | 48263086886 | success |
| `daily-scrutiny-engine` | 48266486853 | failure | 48254522370 | success |
| `daily-top-picks-filter` | 48266055737 | failure | 48261725649 | success |
| `daily_runs` | 48265869022 | failure | 48197485753 | success |
| `data-pipeline-test` | 48266000466 | failure | 48243905003 | success |
| `db-backup-email` | 48266458252 | failure | 48230581157 | success |
| `db-credentials-test` | 45763680381 | success | 45758301886 | success |
| `db-sync-bidirectional` | 48265995385 | failure | 48263901741 | success |
| `db-sync-to-mirror` | 48266466314 | failure | 48249372975 | success |
| `deals-refresh` | 48266528692 | failure | 47844994805 | success |
| `decile-separation-test` | 48266049355 | failure | 48248108284 | success |
| `deploy-alpha-dashboard` | 48266316001 | failure | 48164839306 | success |
| `deploy-battleground-ftp` | 48268091104 | success | 48278196026 | success |
| `deploy-competition-to-site` | 48275934161 | success | 48278244512 | success |
| `deploy-fc-frontend` | 48266068185 | failure | 48164839189 | success |
| `deploy-friendtracker` | 48266050945 | failure | 48164839518 | success |
| `deploy-fte-events-json` | 48266530950 | failure | 48233853192 | success |
| `deploy-fte-index` | 48266329490 | failure | 48233853222 | success |
| `deploy-fte-integrations` | 48266005612 | failure | 48164839486 | success |
| `deploy-vetted-picks` | 48266074599 | failure | 48264560386 | success |
| `dna-mutation-cycle` | 48266565008 | failure | 48259572471 | success |
| `dna_strategy_pipeline` | 48266127714 | failure | 48262356786 | success |
| `dxy-state-update` | 48266069817 | failure | 48075614417 | success |
| `dynamic-alpha-engine` | 48265907510 | failure | 48262150868 | success |
| ... +188 more in JSON | | | | |
