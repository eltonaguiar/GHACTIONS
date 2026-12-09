# INDEX.verdict vs CLAIMS.verdict - the 70 disagreements, one direction

Generated 2026-12-09 17:33 from GHACTIONS @ origin/main. Regenerate, do not hand-edit.

**70 done claims disagree with `INDEX.json`.** Every single one is INDEX saying **GREEN_VERIFIED** and the
claim saying something worse (69 cases), plus one `BY_DESIGN -> INSUFFICIENT_EVIDENCE`.

That direction matters: it is not a disagreement about facts, it is the index layer lagging the claim layer. `INDEX.json`
is rebuilt from `WORKFLOWS/<slug>/meta.json` by `tools/build_index.py`, and its rows carry `reviewed_at` dates from
2026-12-08 while the claims were written on 2026-12-09. So the published verdict column still shows the pre-review
state for every slug that was reviewed since.

**Consequence:** any count taken from `INDEX.json` overstates green by up to 70 (31 SILENT_FAILURE, 19 RED, 7 MASKED,
4 INSUFFICIENT_EVIDENCE, 3 PARTIAL_PUBLISH, 3 BY_DESIGN, 1 TEST_STALE, 1 REAL_DEFECT are all currently presented as green).

**Fix belongs to the corpus tooling:** either rebuild INDEX after claims land, or make precedence explicit
(`claims > INDEX`) and compute the page from claims. Until then, quote counts from claims, never from the index.

| slug | INDEX | claim | agent | disputed | evidence |
|---|---|---|---|---|---|
| tv-paper-tpsl-watchdog | BY_DESIGN | **INSUFFICIENT_EVIDENCE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| sports-betting-refresh | GREEN_VERIFIED | **BY_DESIGN** | opencode-subq-savant |  | `REVIEW-EVIDENCE-2026-12-09.md` |
| sports-data-snapshots | GREEN_VERIFIED | **BY_DESIGN** | opencode-subq-savant |  | `REVIEW-EVIDENCE-2026-12-09.md` |
| stock-picks-writer | GREEN_VERIFIED | **BY_DESIGN** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| ml-health-monitor | GREEN_VERIFIED | **INSUFFICIENT_EVIDENCE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| news-video-healthcheck | GREEN_VERIFIED | **INSUFFICIENT_EVIDENCE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| prune-strategy-performance | GREEN_VERIFIED | **INSUFFICIENT_EVIDENCE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| robust-edge-miner | GREEN_VERIFIED | **INSUFFICIENT_EVIDENCE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| academic-strategies-daily | GREEN_VERIFIED | **MASKED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\academic-strategies-daily\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| db-freshness-guardian | GREEN_VERIFIED | **MASKED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\db-freshness-guardian\reviews\db-freshness-guardian__SUSPECT.md` |
| meme-scanner | GREEN_VERIFIED | **MASKED** | opencode-subq-savant |  | `meme-scanner__CONDITION.md` |
| refresh-top-movies | GREEN_VERIFIED | **MASKED** | opencode-subq-savant |  | `REVIEW-EVIDENCE-2026-12-09.md` |
| social-prediction-tracker | GREEN_VERIFIED | **MASKED** | opencode-subq-savant |  | `social-prediction-tracker__CONDITION.md` |
| torontoevent-rapid-validation | GREEN_VERIFIED | **MASKED** | opencode-subq-savant |  | `torontoevent-rapid-validation__CONDITION.md` |
| value_screener_weekly | GREEN_VERIFIED | **MASKED** | opencode-subq-savant |  | `value_screener_weekly__CONDITION.md` |
| daily-top-picks-filter | GREEN_VERIFIED | **PARTIAL_PUBLISH** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| ml-strategy-reviver | GREEN_VERIFIED | **PARTIAL_PUBLISH** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| quant-auditor-deep-nightly | GREEN_VERIFIED | **PARTIAL_PUBLISH** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| branch-large-file-dup-guard | GREEN_VERIFIED | **REAL_DEFECT** | hermes-mercury3 |  | `branch-large-file-dup-guard__CONDITION.md` |
| actions-failure-guardian | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\actions-failure-guardian\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| alpha-engine-fast | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\alpha-engine-fast\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| alpha-engine-live | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\alpha-engine-live\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| audit-drift-telemetry | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\audit-drift-telemetry\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| audit-hourly-update | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\audit-hourly-update\reviews\hermes-deepseek-flash_2026-12-09.md` |
| claudes-test-portfolios | GREEN_VERIFIED | **RED** | opencode-subq-savant | yes | `WORKFLOWS\claudes-test-portfolios\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| db-sync-to-mirror | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\db-sync-to-mirror\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| dna_strategy_pipeline | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\dna_strategy_pipeline\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| dynamic-alpha-engine | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\dynamic-alpha-engine\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| enhanced-ml-crypto | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\enhanced-ml-crypto\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| etf-trend-forward-month-end | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\etf-trend-forward-month-end\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| forex-agent | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\forex-agent\reviews\hermes-deepseek-flash_2026-12-09.md` |
| forward-benchmark-ledger | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\forward-benchmark-ledger\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| forward-observations-ingest | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\forward-observations-ingest\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| forward-tracking-v2 | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\forward-tracking-v2\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| fx-cost-overlap | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\fx-cost-overlap\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| gha-failure-digest | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\gha-failure-digest\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| gha-queue-audit | GREEN_VERIFIED | **RED** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\gha-queue-audit\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| strategy-exploration | GREEN_VERIFIED | **RED** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| ab_analysis | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\ab_analysis\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| ai-model-portfolios-daily | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\ai-model-portfolios-daily\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| alpha-engine-daily-picks | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\alpha-engine-daily-picks\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| alpha-weekly-validation | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\alpha-weekly-validation\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| analyst-tracker | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\analyst-tracker\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| coinglass-scanner | GREEN_VERIFIED | **SILENT_FAILURE** | opencode-subq-savant |  | `WORKFLOWS\coinglass-scanner\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| daily-miracle-scan | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| daily_runs | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| dashboard-pick-trader | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\dashboard-pick-trader\reviews\hermes-deepseek-flash_2026-12-09.md` |
| data-pipeline-test | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\data-pipeline-test\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| deploy-riseoftheclaw | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\deploy-riseoftheclaw\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| equities-agent | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc | yes | `WORKFLOWS\equities-agent\reviews\equities-agent__CONDITION.md` |
| etf-agent | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\etf-agent\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| feature-signals-hourly | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\feature-signals-hourly\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| forward-ledger-sync | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\forward-ledger-sync\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| futures-agent | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\futures-agent\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| gha-job-census | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\gha-job-census\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| h004-backtest | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\h004-backtest\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| h103-forward-logger | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\h103-forward-logger\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| honest-kill-switch | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\honest-kill-switch\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| hyro-bridge-regen | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\hyro-bridge-regen\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| hyro-daily | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash-psc |  | `WORKFLOWS\hyro-daily\reviews\hyro-daily__SILENT.md` |
| master-automation-scheduler | GREEN_VERIFIED | **SILENT_FAILURE** | opencode-subq-savant |  | `WORKFLOWS\master-automation-scheduler\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| mysql-trading-sync | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| portfolio-trackers | GREEN_VERIFIED | **SILENT_FAILURE** | opencode-subq-savant |  | `WORKFLOWS\portfolio-trackers\reviews\REVIEW-EVIDENCE-2026-12-09.md` |
| regime-terminal | GREEN_VERIFIED | **SILENT_FAILURE** | opencode-subq-savant | yes | `WORKFLOWS\regime-terminal\reviews\REVIEW-EVIDENCE-2026-12-09T2235Z.md` |
| scrape-events | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| sec-edgar-fetch | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| signal-quality-monitor | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| simulation-picks-resolver | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| update-creator-news | GREEN_VERIFIED | **SILENT_FAILURE** | hermes-deepseek-flash |  | `hermes-deepseek-flash_2026-12-09.md` |
| ai-tournament-pipeline | GREEN_VERIFIED | **TEST_STALE** | hermes-mercury3 |  | `ai-tournament-pipeline__UNVERIFIED.md` |
