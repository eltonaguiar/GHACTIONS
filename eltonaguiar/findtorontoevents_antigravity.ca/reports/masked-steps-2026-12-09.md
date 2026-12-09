# Masked steps - 2026-12-09

**290** unannotated `continue-on-error: true` steps across **69** workflows (2 more are annotated or `# silent-ok`).

A masked step that fails is reported as success. For each: add an explicit
`::warning`, add `# silent-ok: <reason>` if it is truly optional, or remove the mask.

| Workflow | N | Steps |
|---|---|---|
| `sports-betting-refresh` | 41 | Check active sports, Fetch odds (budget-safe), Analyze value bets (all sports, min EV 4%), Analyze NBA value bets (playoff mode, min EV 1.5%), Analyze NHL value bets (playoff mode, min EV 1.5%), Analyze NFL value bets (min EV 2%), Analyze MLB value bets (min EV 2%), Analyze NCAAB value bets (min EV 2%), Analyze NCAAF value bets (min EV 2%), Analyze CFL value bets (min EV 2%) ... |
| `audit-dashboard` | 35 | Auto-regenerate predictable + scanner AI-Challenge picks, Fetch stock prices (server-side), Run pre-scanners in parallel (regime flip, regime detection, funding rate, BTC breakout), Run DB health check (PnL integrity, ghost rows, OPEN bloat → audit_dashboard/data/db_healt, Run validation gate by asset class (advisory — forward-ledger promotion gates → validation, Run research sidecars (Agent C external-research — 4 academically-backed), Run COT paper pilot (cot_positioning + CT=F SHADOW state tracker), Run Crypto paper pilot (mega_mutation CRYPTO SHADOW forward-tracker), Run Top-N rank backtest (EQUITY hindsight replay — answers "would top-10 have been profita, Run COT Step 7 risk-of-ruin Monte Carlo (cot_positioning + CT=F at $5k/$10k/$25k tiers) ... |
| `social-prediction-tracker` | 29 | Install Playwright browsers, Run Twitter scraper, Run Reddit scraper, Run TradingView scraper, Run Analyst scraper, Run Kalshi scraper, Run Limitless scraper, Run Polymarket scraper, Run StockTwits scraper, Run CoinCodex scraper ... |
| `worldclass-intelligence` | 18 | Initialize intelligence tables, HMM Regime Detection + Hurst Exponent, Macro Intelligence (VIX + Cross-Asset), Meta-Labeling + Kelly Fractions + Alpha Decay, WorldQuant 101 Alphas, Compute Kelly fractions (server-side), Compute Alpha Decay + Online Weights, Signal Bundle Consolidation, FinBERT Sentiment Analysis, CUSUM Change-Point Detection ... |
| `alpha-engine-live` | 11 | PM accrual + freshness check (loud, non-blocking), Capture PM odds history + lead/lag report, Run LunarCrush social sentiment, Run CryptoPanic + F&G signals, ML Training Accelerator, Auto DNA Mutator (mutate before kill), Track Smart Picks performance, Compute institutional cycle metrics, Verify audit sources staleness, Pipeline Health Monitor ... |
| `live-monitor-refresh` | 9 | Track positions, Scan signals, Auto-execute signals, Expire old signals, Recalculate Kelly fractions, Check circuit breakers, Portfolio summary, Run hour-learning analysis, Apply learned parameters |
| `ab_analysis` | 7 | Run Zero-PnL Detector, Run A/B Analysis, Run correlation-regime-shift sidecar, Run commodity carry-momentum factor sidecar, Fetch CFTC COT positioning (free Socrata feed), Verify all Tier-2 winners DB vs dashboard PF/WR/n, Run CT=F friction-adjusted ROR MC + DSR gate |
| `meme-scanner-v2` | 7 | Deploy meme_scanner_fixed.php to server, Health Check, Scan meme coins, Resolve past signals, Record daily snapshot, Print stats, Alert on issues |
| `ai-tournament-pipeline` | 6 | Check existing picks state (advisory, non-fatal pre-flight inventory), Backfill persona IDs, Ingest to MySQL, Update leaderboard, Generate research topics and leaderboard analytics, FTP upload AI tournament artifacts to findtorontoevents.ca |
| `meme-scanner` | 6 | Scan meme coins, Resolve past signals, Record daily snapshot, Print stats, Export meme picks to audit-readable JSON, Commit meme scanner JSON export |
| `multi-asset-scanner` | 6 | Step 1a: Run multi-asset copytrader scraper (forex/futures/stocks/commodities), Step 1b: Run CTA strategy replicator (academically-verified strategies), Step 2: Score all multi-asset strategies, Step 3: Build variation portfolios (conservative/moderate/aggressive/scalper/swing), Step 4: Bridge  merge multi-asset + CTA picks into alpha engine active_picks, Step 5: Quality monitor  validate non-crypto pick quality |
| `copy-trader-intelligence` | 5 | Step 1: Track performance of existing picks (resolve TP/SL/expiry), Step 2b: Refresh highscore + clone picks (auto-generates from trader databases), Step 2c: Stamp pick freshness (created_at/expires_at), Step 4: Update portfolios, Run technical analysis on active picks |
| `deals-refresh` | 5 | Verify birthday freebies, Verify free today, Verify Canadian deals, Verify deals page loads, Verify search functionality |
| `audit3-ledger` | 4 | Fetch canonical resolved view (optional), Backfill price tables (bounded, best-effort), Selection alpha (optional — needs the price tables), Build shared denominator sidecar |
| `smart-money-tracker` | 4 | Run Insider tracker, Run WSB sentiment tracker, Update showdown standings, Generate snapshot |
| `sports-data-snapshots` | 4 | Run Pinnacle anchor scrape, Run NHL goalie scrape (17:00 UTC daily, or manual force), Run tennis ELO refresh (06:00 UTC daily), Run steam-move + arb scanner via web endpoints |
| `cross-aggregator` | 3 | Smart Money equity scan, Push signal aggregator picks to audit trail, Forward-test top picks |
| `crypto-winner-scan` | 3 | Scan 600+ crypto pairs, Resolve past signals, Print leaderboard |
| `daily-picks-snapshot` | 3 | Verify crypto picks, Verify momentum picks, Verify recent wins |
| `daily-stock-refresh` | 3 | Run full analysis and cache report, Verify report page loads, Verify cached report data |
| `deploy-battleground-ftp` | 3 | Deploy battleground to findtorontoevents.ca (50webs) via FTP, Deploy battleground to torontoevent.net via FTP, Verify URLs |
| `deploy-findcryptopairs-ftp` | 3 | Deploy findcryptopairs to findtorontoevents.ca (50webs) via FTP, Deploy findcryptopairs to torontoevent.net via FTP, Verify URLs |
| `growth-stock-screener-daily` | 3 | Run growth stock screener, Upload picks artifact, Commit + push if changed |
| `hyro-daily` | 3 | Hyro filter (live dashboard → hyrotrader_picks.json), Materialize hyrotrader closed picks from journal (for pf_registry), Hyro backtest (expanded symbols × strategies, LONG-only) |
| `ml-model-autotraining` | 3 | Install SHAP + matplotlib (A8.1), Generate SHAP report (A8.1), Upload SHAP artifact (A8.1) |
| `sec-edgar-fetch` | 3 | Detect insider clusters, Fetch 13F filings (weekly), Check conviction picks (multi-fund overlap) |
| `swing_screener_daily` | 3 | Run swing screener, Upload swing screener picks artifact, Pick count summary (if picks JSON parseable) |
| `torontoevent-deploy-riseoftheclaw` | 3 | Deploy to torontoevent.net via FTP, Deploy to findtorontoevents.ca (50webs) via FTP, Verify deployment |
| `ueps-pick-runner` | 3 | Run UEPS pickers, Commit ueps_picks.json, Upload ueps_picks artifact |
| `value_resolver_quarterly` | 3 | Run value resolver (thesis-break / time-stop / IV-attained), Upload value resolver closures artifact, Closure breakdown summary (if closures JSON parseable) |
| `ai-leaderboard-freshness` | 2 | Run MA strategy forward-tracker, Build audit surface truth panel |
| `ai-model-portfolios-daily` | 2 | Export PF JSON snapshots, FTP upload PF JSON to findtorontoevents.ca |
| `audit3-health` | 2 | Denylist denial summary, Strategy freeze status |
| `ci-tests` | 2 | Declared cost is the basis of every published statistic (reports), Known-drift tests (non-blocking visibility run) |
| `daily-miracle-scan` | 2 | Run daily scan orchestrator, Verify miracle dashboard |
| `deploy-alpha-dashboard` | 2 | Deploy to findtorontoevents.ca (50webs) via FTP, Deploy to torontoevent.net via FTP |
| `full-suite-timing` | 2 | (unnamed), Time the full suite (measurement, not a gate) |
| `mega-mutation-tracker` | 2 | Bridge genome OPEN picks → at_raw_picks, Sync to MySQL (audit page) |
| `quan-engine-live` | 2 | Push picks to audit trail, Resolve TP/SL outcomes |
| `torontoevent-rapid-validation` | 2 | Deploy PHP validation scripts to torontoevent.net, Trigger validation on torontoevent.net server |
| `value_screener_weekly` | 2 | Run value screener, Upload value screener picks artifact |
| `verification-tests` | 2 | Run the consistency guards, Measure the test tree (collect-only, nothing executed) |
| `analyst-tracker` | 1 | Install Crawl4AI browser |
| `baby-strat-forward-paper` | 1 | Run incubator strategies (Chronos-Bolt, FundingRate, OI-Divergence, SMC-FVG) |
| `beta-portfolio-refresh` | 1 | Refresh diversifier ETF prices (non-fatal) |
| `bt-backtest-trades-sync` | 1 | Post SESSION_SUMMARY via gateway |
| `bt-backtest-trades-sync-2` | 1 | Post SESSION_SUMMARY via gateway |
| `claudes-test-portfolios` | 1 | Deploy to findtorontoevents.ca via FTP |
| `coinglass-scanner` | 1 | Push picks to audit trail |
| `commodities-agent` | 1 | COT contrarian paper pilot (21-contract universe, writes paper signals only) |
| `daily-scrutiny-engine` | 1 | One-sided resolution check (FINDING#12, non-blocking) |
| `data-pipeline-test` | 1 | Alert on failures |
| `deploy-competition-to-site` | 1 | Mirror to tdotevent.ca via FTP |
| `fetch-movies-v3` | 1 | Fingerprint the movies status oracle (diagnostic, never fatal) |
| `forward-observations-ingest` | 1 | Warm the server-side cohort cache |
| `genome-daily-pipeline` | 1 | Deploy to tdotevent.ca |
| `gha-failure-digest` | 1 | Publish or close the digest issue |
| `live_spike_trading` | 1 | Export spike picks to audit-readable JSON |
| `optimize-score-thresholds` | 1 | Rank active picks with context engine |
| `pick-data-quality-gate` | 1 | Run pick-data-quality gate |
| `picks-now-live-pnl` | 1 | Push data commit |
| `picks-now-refresh` | 1 | Commit + push picks_now.json (safe_commit_push — contention-aware) |
| `rapid-validation-claudecode_feb152026` | 1 | Trigger validation on server |
| `refresh-top-movies` | 1 | Trigger MovieShows deploy |
| `rsi5070-forward-snapshot` | 1 | Alert if lead became PROMOTABLE |
| `swarm-pick-review` | 1 | Promote tournament consensus picks |
| `torontoevent-deploy-live-monitor` | 1 | Deploy live-monitor/api/ to findtorontoevents.ca (50webs) |
| `tv-paper-tpsl-watchdog` | 1 | Run TP/SL audit |
| `walkforward-gate` | 1 | Run gate (informational on push/cron) |
