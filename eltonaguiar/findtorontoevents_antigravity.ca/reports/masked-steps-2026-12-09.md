# Masked steps - 2026-12-09

**191** unannotated `continue-on-error: true` steps across **50** workflows (43 more are annotated or `# silent-ok`). YAML read from origin/main for 417 workflows (27 snapshot fallbacks).

| Class | Count | Risk |
|---|---|---|
| other | 105 | MED |
| fetch | 68 | LOW |
| deploy | 8 | HIGH |
| writer | 8 | HIGH |
| notify | 2 | LOW |

A masked **writer/deploy** hides a real defect. A masked fetch/notify is usually fine.

## HIGH risk first (writer / deploy)

| Workflow | Step | Line | Class |
|---|---|---|---|
| `claudes-test-portfolios` | Deploy to findtorontoevents.ca via FTP | 109 | deploy |
| `copy-trader-intelligence` | Step 4: Update portfolios | 131 | writer |
| `deploy-battleground-ftp` | Verify URLs | 184 | deploy |
| `genome-daily-pipeline` | Deploy to tdotevent.ca | 316 | deploy |
| `growth-stock-screener-daily` | Commit + push if changed | 71 | writer |
| `live_spike_trading` | Export spike picks to audit-readable JSON | 123 | writer |
| `mega-mutation-tracker` | Bridge genome OPEN picks → at_raw_picks | 60 | writer |
| `mega-mutation-tracker` | Sync to MySQL (audit page) | 68 | writer |
| `meme-scanner` | Export meme picks to audit-readable JSON | 103 | writer |
| `meme-scanner` | Commit meme scanner JSON export | 142 | writer |
| `refresh-top-movies` | Trigger MovieShows deploy | 63 | deploy |
| `smart-money-tracker` | Update showdown standings | 221 | writer |
| `sports-data-snapshots` | Run steam-move + arb scanner via web endpoints | 201 | deploy |
| `torontoevent-deploy-riseoftheclaw` | Verify deployment | 355 | deploy |
| `torontoevent-rapid-validation` | Deploy PHP validation scripts to torontoevent.net | 57 | deploy |
| `value_screener_weekly` | Upload value screener picks artifact | 128 | deploy |

## All workflows

| Workflow | N | HIGH | Classes |
|---|---|---|---|
| `mega-mutation-tracker` | 2 | 2 | writer |
| `meme-scanner` | 6 | 2 | fetch, writer |
| `claudes-test-portfolios` | 1 | 1 | deploy |
| `copy-trader-intelligence` | 1 | 1 | writer |
| `deploy-battleground-ftp` | 1 | 1 | deploy |
| `genome-daily-pipeline` | 1 | 1 | deploy |
| `growth-stock-screener-daily` | 3 | 1 | other, writer |
| `live_spike_trading` | 1 | 1 | writer |
| `refresh-top-movies` | 1 | 1 | deploy |
| `smart-money-tracker` | 4 | 1 | fetch, other, writer |
| `sports-data-snapshots` | 4 | 1 | deploy, other |
| `torontoevent-deploy-riseoftheclaw` | 1 | 1 | deploy |
| `torontoevent-rapid-validation` | 2 | 1 | deploy, fetch |
| `value_screener_weekly` | 2 | 1 | deploy, other |
| `ab_analysis` | 7 | 0 | other |
| `ai-leaderboard-freshness` | 1 | 0 | other |
| `ai-model-portfolios-daily` | 1 | 0 | other |
| `ai-tournament-pipeline` | 1 | 0 | other |
| `analyst-tracker` | 1 | 0 | other |
| `audit3-health` | 1 | 0 | other |
| `audit3-ledger` | 1 | 0 | other |
| `baby-strat-forward-paper` | 1 | 0 | other |
| `bt-backtest-trades-sync` | 1 | 0 | fetch |
| `bt-backtest-trades-sync-2` | 1 | 0 | fetch |
| `coinglass-scanner` | 1 | 0 | other |
| `cross-aggregator` | 3 | 0 | other |
| `crypto-winner-scan` | 2 | 0 | fetch |
| `daily-miracle-scan` | 1 | 0 | fetch |
| `daily-picks-snapshot` | 3 | 0 | fetch |
| `data-pipeline-test` | 1 | 0 | other |
| `deals-refresh` | 5 | 0 | fetch |
| `deploy-findcryptopairs-ftp` | 1 | 0 | fetch |
| `live-monitor-refresh` | 9 | 0 | fetch |
| `meme-scanner-v2` | 6 | 0 | fetch, notify, other |
| `ml-model-autotraining` | 3 | 0 | other |
| `multi-asset-scanner` | 6 | 0 | other |
| `optimize-score-thresholds` | 1 | 0 | other |
| `pick-data-quality-gate` | 1 | 0 | other |
| `quan-engine-live` | 2 | 0 | other |
| `rapid-validation-claudecode_feb152026` | 1 | 0 | fetch |
| `sec-edgar-fetch` | 3 | 0 | fetch |
| `social-prediction-tracker` | 28 | 0 | notify, other |
| `sports-betting-refresh` | 39 | 0 | fetch, other |
| `swarm-pick-review` | 1 | 0 | other |
| `swing_screener_daily` | 3 | 0 | other |
| `ueps-pick-runner` | 2 | 0 | other |
| `value_resolver_quarterly` | 3 | 0 | other |
| `verification-tests` | 2 | 0 | other |
| `walkforward-gate` | 1 | 0 | other |
| `worldclass-intelligence` | 17 | 0 | fetch, other |
