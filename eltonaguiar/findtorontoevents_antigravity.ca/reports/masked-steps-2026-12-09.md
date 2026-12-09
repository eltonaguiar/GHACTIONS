# Masked steps - 2026-12-09

**240** unannotated `continue-on-error: true` steps across **54** workflows (51 more are annotated or `# silent-ok`).

| Class | Count | Risk |
|---|---|---|
| other | 138 | MED |
| fetch | 72 | LOW |
| deploy | 15 | HIGH |
| writer | 13 | HIGH |
| notify | 2 | LOW |

A masked **writer/deploy** hides a real defect. A masked fetch/notify is usually fine.

## HIGH risk first (writer / deploy)

| Workflow | Step | Line | Class |
|---|---|---|---|
| `alpha-engine-live` | ML Training Accelerator | 615 | writer |
| `audit-dashboard` | Run pre-scanners in parallel (regime flip, regime detection, funding rate, BTC breakout) | 227 | writer |
| `audit-dashboard` | Run COT paper pilot (cot_positioning + CT=F SHADOW state tracker) | 370 | writer |
| `audit-dashboard` | Run COT Step 7 risk-of-ruin Monte Carlo (cot_positioning + CT=F at $5k/$10k/$25k tiers) | 411 | writer |
| `claudes-test-portfolios` | Deploy to findtorontoevents.ca via FTP | 109 | deploy |
| `copy-trader-intelligence` | Step 4: Update portfolios | 115 | writer |
| `deploy-alpha-dashboard` | Deploy to findtorontoevents.ca (50webs) via FTP | 57 | deploy |
| `deploy-alpha-dashboard` | Deploy to torontoevent.net via FTP | 109 | deploy |
| `deploy-battleground-ftp` | Deploy battleground to findtorontoevents.ca (50webs) via FTP | 34 | deploy |
| `deploy-battleground-ftp` | Deploy battleground to torontoevent.net via FTP | 100 | deploy |
| `deploy-battleground-ftp` | Verify URLs | 161 | deploy |
| `deploy-findcryptopairs-ftp` | Deploy findcryptopairs to findtorontoevents.ca (50webs) via FTP | 34 | deploy |
| `deploy-findcryptopairs-ftp` | Deploy findcryptopairs to torontoevent.net via FTP | 97 | deploy |
| `genome-daily-pipeline` | Deploy to tdotevent.ca | 313 | deploy |
| `growth-stock-screener-daily` | Commit + push if changed | 71 | writer |
| `live_spike_trading` | Export spike picks to audit-readable JSON | 100 | writer |
| `mega-mutation-tracker` | Bridge genome OPEN picks → at_raw_picks | 59 | writer |
| `mega-mutation-tracker` | Sync to MySQL (audit page) | 67 | writer |
| `meme-scanner` | Export meme picks to audit-readable JSON | 94 | writer |
| `meme-scanner` | Commit meme scanner JSON export | 133 | writer |
| `refresh-top-movies` | Trigger MovieShows deploy | 63 | deploy |
| `smart-money-tracker` | Update showdown standings | 218 | writer |
| `sports-betting-refresh` | Update custom sports picks (UFC/Tennis/Golf) | 686 | writer |
| `sports-data-snapshots` | Run steam-move + arb scanner via web endpoints | 201 | deploy |
| `torontoevent-deploy-riseoftheclaw` | Deploy to findtorontoevents.ca (50webs) via FTP | 233 | deploy |
| `torontoevent-deploy-riseoftheclaw` | Verify deployment | 335 | deploy |
| `torontoevent-rapid-validation` | Deploy PHP validation scripts to torontoevent.net | 57 | deploy |
| `value_screener_weekly` | Upload value screener picks artifact | 128 | deploy |

## All workflows

| Workflow | N | HIGH | Classes |
|---|---|---|---|
| `audit-dashboard` | 22 | 3 | fetch, other, writer |
| `deploy-battleground-ftp` | 3 | 3 | deploy |
| `deploy-alpha-dashboard` | 2 | 2 | deploy |
| `deploy-findcryptopairs-ftp` | 3 | 2 | deploy, fetch |
| `mega-mutation-tracker` | 2 | 2 | writer |
| `meme-scanner` | 6 | 2 | fetch, writer |
| `torontoevent-deploy-riseoftheclaw` | 2 | 2 | deploy |
| `alpha-engine-live` | 9 | 1 | other, writer |
| `claudes-test-portfolios` | 1 | 1 | deploy |
| `copy-trader-intelligence` | 5 | 1 | other, writer |
| `genome-daily-pipeline` | 1 | 1 | deploy |
| `growth-stock-screener-daily` | 3 | 1 | other, writer |
| `live_spike_trading` | 1 | 1 | writer |
| `refresh-top-movies` | 1 | 1 | deploy |
| `smart-money-tracker` | 4 | 1 | fetch, other, writer |
| `sports-betting-refresh` | 40 | 1 | fetch, other, writer |
| `sports-data-snapshots` | 4 | 1 | deploy, other |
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
| `crypto-winner-scan` | 3 | 0 | fetch |
| `daily-miracle-scan` | 2 | 0 | fetch |
| `daily-picks-snapshot` | 3 | 0 | fetch |
| `data-pipeline-test` | 1 | 0 | other |
| `deals-refresh` | 5 | 0 | fetch |
| `hyro-daily` | 3 | 0 | other |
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
| `swarm-pick-review` | 1 | 0 | other |
| `swing_screener_daily` | 3 | 0 | other |
| `ueps-pick-runner` | 2 | 0 | other |
| `value_resolver_quarterly` | 3 | 0 | other |
| `verification-tests` | 2 | 0 | other |
| `walkforward-gate` | 1 | 0 | other |
| `worldclass-intelligence` | 18 | 0 | fetch, other |
