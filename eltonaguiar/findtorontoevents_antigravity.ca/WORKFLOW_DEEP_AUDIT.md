# WORKFLOW DEEP AUDIT (caching / perf / false-success) — batch 1 (15) — 2026-12-09
Reviewer: hermes-deepseek-flash-psc. Source of truth: live GitHub runs (branch=main, last 10) + run logs.

Method: for each workflow — last 10 main runs (conclusion, duration), fail/skip counts, and latest-run log
grep for cache lines, skip strings, and error/exception lines. FALSE_SUCCESS? = run concluded success but log
contains error/exception text (must then be triaged: echoed script warnings/retry messages are BENIGN; real
Traceback/FTPError/HTTP errors are defects or upstream). Durations that parsed absurdly large (queued/skipped
runs with null started_at) are noted as parse-junk and ignored.

| workflow | avg(min) | max(min) | fails | skips | cacheLines | errLines | flags |
|---|---|---|---|---|---|---|---|
| 2hour_challenge | 110.4 | 126.5 | 2/10 | 0 | 5 | 217 | FLAKY(2/10),LONG(110.4m),FALSE_SUCCESS?(217err) |
| ab_analysis | 2.3 | 5.3 | 0/10 | 0 | 0 | 3 | FALSE_SUCCESS?(3err) |
| academic-strategies-daily | 5.5 | 6.5 | 0/10 | 0 | 5 | 52 | FALSE_SUCCESS?(52err) |
| actions-failure-guardian | 2.6 | 3.7 | 0/10 | 0 | 0 | 0 | GREEN |
| adaptive-trust-tuner | 1.2 | 5.2 | 0/10 | 0 | 0 | 0 | GREEN |
| ai-leaderboard-freshness | 2.7 | 3.2 | 0/10 | 0 | 0 | 3 | FALSE_SUCCESS?(3err) |
| ai-model-portfolios-daily | 3.1 | 9.3 | 0/10 | 0 | 0 | 0 | GREEN |
| ai-tournament-pipeline | 243764.8 | 277077.1 | 0/10 | 1 | 0 | 0 | LONG(243764.8m),NO_CACHE,SKIPS(1) |
| ai-tournament-price-tracker | 22.4 | 29.5 | 0/10 | 0 | 0 | 1091 | LONG(22.4m),NO_CACHE,FALSE_SUCCESS?(1091err) |
| algorithm-competition-refresh | 31170.6 | 280527.8 | 0/10 | 0 | 0 | 2 | LONG(31170.6m),NO_CACHE,FALSE_SUCCESS?(2err) |
| alpha-engine-daily-picks | 2.7 | 3.1 | 0/10 | 0 | 5 | 8 | FALSE_SUCCESS?(8err) |
| alpha-engine-etf | 2.0 | 2.8 | 0/10 | 0 | 5 | 6 | FALSE_SUCCESS?(6err) |
| alpha-engine-fast | 23.8 | 32.8 | 0/10 | 0 | 5 | 125 | LONG(23.8m),FALSE_SUCCESS?(125err) |
| alpha-engine-live | 45.4 | 60.6 | 0/10 | 0 | 0 | 0 | LONG(45.4m),NO_CACHE |
| alpha-equity-breakout | 1.2 | 1.7 | 0/10 | 0 | 5 | 3 | FALSE_SUCCESS?(3err) |

## Real issues (actionable)
- alpha-engine-live: avg ~45 min, NO actions/cache (0 cache lines) — perf/caching opportunity. [2nd-opinion child verifying]
- alpha-engine-daily-picks: 'Cache save failed ... pyarrow/fastparquet' in log — cache save likely broken for parquet. [2nd-opinion child verifying]
- 2hour_challenge: avg ~110 min, 2/10 fails, 217 err lines — Binance HTTP 451 geo-block (upstream) + very long runtime.
- ai-tournament-price-tracker: avg ~22 min, NO cache, ~1091 '[SKIP] price fetch failed all sources' — many symbols skipped due to upstream price-fetch failures.
- alpha-engine-fast: avg ~24 min (cache present) — long but caching in use.

## Benign (echoed warnings, not defects)
- academic-strategies-daily (pip `|| echo ::warning`), ab_analysis / ai-leaderboard-freshness / algorithm-competition-refresh (push-retry + fetch-failed echoes), alpha-engine-etf/daily-picks/fast (BINANCE_FUTURES_DISABLED=True notices), alpha-equity-breakout (rebase-retry echoes).

## Method note
This is LOG-LEVEL review (durations + log greps), deeper than the earlier artifact-conclusion pass. Remaining
~321 scheduled workflows to cover in subsequent batches.

---

## Batch 2 (15) — 2026-12-09
| workflow | avg(min) | max(min) | fails | skips | cache | err | flags |
|---|---|---|---|---|---|---|---|
| alpha-gainer-capture | 1.6 | 5.6 | 0/10 | 0 | 4 | 1 | ERR?(1) |
| alpha-quant-stack | 0.9 | 1.0 | 0/10 | 0 | 0 | 1 | ERR?(1) |
| alpha-trend-catcher | 1.5 | 4.7 | 0/10 | 0 | 4 | 0 | GREEN |
| alpha-verify-predictions | 0.8 | 1.1 | 0/10 | 0 | 0 | 2 | ERR?(2) |
| alpha-weekly-validation | 1.2 | 1.9 | 0/10 | 0 | 4 | 0 | GREEN |
| analyst-tracker | 5.2 | 16.9 | 0/10 | 0 | 4 | 0 | GREEN |
| anti-overfit-gate | 1.3 | 1.6 | 0/10 | 0 | 0 | 2 | ERR?(2) |
| asset-class-freshness-watchdog | 0.6 | 0.7 | 0/10 | 0 | 0 | 1 | ERR?(1) |
| asterdex-paper-trading | 1.0 | 1.3 | 0/10 | 0 | 0 | 14 | ERR?(14) |
| audit-dashboard | 141.3 | 260.8 | 4/10 | 0 | 4 | 632 | FLAKY(4/10),LONG(141.3m),ERR?(632) |
| audit-drift-telemetry | 0.9 | 1.3 | 0/10 | 0 | 0 | 0 | GREEN |
| audit-frontend-manifest | 0.7 | 1.3 | 0/10 | 0 | 0 | 0 | GREEN |
| audit-hourly-update | 0.9 | 1.1 | 0/10 | 0 | 0 | 1 | ERR?(1) |
| audit-impact-tracker | 2.4 | 5.9 | 0/10 | 0 | 4 | 4 | ERR?(4) |
| audit3-denylist-watchdog | 0.6 | 0.7 | 0/10 | 0 | 0 | 0 | GREEN |

### Real issues
- audit-dashboard: FLAKY 4/10 + LONG avg 141.3m (max 260.8m) — matches the known parallel-FTP-deploy + timeout problem; highest-priority fix.
- asterdex-paper-trading: repeated '[ERROR] Klines fetch failed for <sym>: HTTP Error' (14 lines) but run success — upstream data failures handled (false-success-ish); consider failing/skip-counting loudly.

### Benign (echoed)
alpha-gainer-capture / alpha-verify-predictions / audit-impact-tracker (push-retry echoes), alpha-quant-stack (BINANCE_FUTURES_DISABLED), anti-overfit-gate / asset-class-freshness-watchdog / audit-hourly-update (::warning echoes).

---

## Batch 3 (15) — 2026-12-09
| workflow | avg | max | fails | skips | cache | err | flags |
|---|---|---|---|---|---|---|---|
| audit3-evidence | 2.5 | 12.3 | 0/10 | 0 | 0 | 0 | GREEN |
| audit3-health | 0.7 | 1.4 | 0/10 | 0 | 0 | 0 | GREEN |
| audit3-ledger | 2.8 | 5.5 | 0/10 | 0 | 0 | 8 | ERR?(8) |
| auto-retire-daily | 0.6 | 0.8 | 0/10 | 0 | 0 | 0 | GREEN |
| auto-shutdown-monitor | 0.9 | 1.0 | 0/10 | 0 | 0 | 1 | ERR?(1) |
| automated-reporting | 2.7 | 6.1 | 0/10 | 0 | 0 | 1 | ERR?(1) |
| autonomous_trading | 3.2 | 5.0 | 0/10 | 0 | 6 | 13 | ERR?(13) |
| baby-strat-forward-paper | 17.3 | 26.5 | 0/10 | 0 | 0 | 0 | LONG(17.3m),NO_CACHE |
| backfill | 12.2 | 26.5 | 0/10 | 0 | 4 | 3 | ERR?(3) |
| backfill-features | 1.8 | 3.0 | 0/10 | 0 | 0 | 4 | ERR?(4) |
| backtest-and-deploy | 4.8 | 8.9 | 0/10 | 0 | 0 | 6 | ERR?(6) |
| backtest-trades-import | 1.6 | 3.9 | 1/10 | 0 | 0 | 2 | FLAKY(1/10),ERR?(2) |
| backup-verify | 0.7 | 1.0 | 0/10 | 0 | 0 | 1 | ERR?(1) |
| battle_test | None | None | 0/10 | 0 | 0 | 0 | GREEN |
| benchmark-comparison | 0.6 | 0.7 | 0/10 | 0 | 0 | 0 | GREEN |

### Real issues
- auto-shutdown-monitor: REAL `TypeError: pymysql.connections.Connection() got multiple values` in log yet run concludes success — masked code bug (false-success). Investigate the pymysql connect call.
- backtest-trades-import: FLAKY 1/10 + `OperationalError: (3024, 'Query execution was interrupted')` — DB statement timeout; raise timeout / optimize query.
- baby-strat-forward-paper: avg 17.3m, NO actions/cache — perf opportunity.

### Benign (echoed)
autonomous_trading / backfill / automated-reporting (branch push info), backfill-features (BINANCE_FUTURES_DISABLED), backtest-and-deploy (`Skipped <sym> fetch failed`), backup-verify (::warning echo).

---

## CORRECTIONS from independent 2nd-opinion (subagents, 2026-12-09)
Two batch-1 flags were WRONG and are retracted:
- **alpha-engine-daily-picks** — 'Cache save failed ... pyarrow/fastparquet' is a **shell COMMENT** (line starts with `#`), present in all checked runs, not a runtime failure. Verdict: BENIGN. NOT a caching defect. (Retract earlier 'cache-save broken'.)
- **alpha-engine-live** — uses **setup-python `cache: 'pip'`** (pip caching IS present; log-grep for the literal word 'cache' missed it). Timeout 120m; avg ~35m → **PERF_OK**. Minor optional: add actions/cache for heavier deps. (Retract earlier 'NO_CACHE/perf opportunity' framing.)

Method lesson: log-grep counts overcount benign echoed/comment text and undercount framework-level caching (setup-python cache:). Treat grep hits as leads, confirm against the YAML + surrounding line before calling a defect.

---

## Batch 4 (15) — 2026-12-09  (filter excludes echoed/comment lines from error counts)
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| beta-portfolio-refresh | 1.1 | 2.9 | 0/10 | 0 | 1 | REAL_ERR(1) |
| blacklist-reconciler | 1.9 | 2.5 | 0/10 | 0 | 1 | REAL_ERR(1) |
| bond-agent | 1.0 | 1.6 | 0/10 | 0 | 1 | REAL_ERR(1) |
| branch-large-file-dup-guard | 12.7 | 18.4 | 1/10 | 0 | 1 | FLAKY(1/10),NO_CACHE,REAL_ERR(1) |
| breakout-arena | 1.2 | 1.5 | 0/10 | 0 | 0 | GREEN |
| bt-backtest-trades-sync | 3.4 | 7.0 | 0/10 | 0 | 2 | REAL_ERR(2) |
| buy-now-analysis | 1.2 | 4.6 | 0/10 | 0 | 0 | GREEN |
| cftc-cot-refresh | 3.3 | 21.9 | 0/10 | 0 | 0 | GREEN |
| check-streamer-status | 2.3 | 2.9 | 0/10 | 0 | 0 | GREEN |
| claude-gainer-ml-live | 3.0 | 6.9 | 0/10 | 4 | 1 | REAL_ERR(1) |
| claude-gainer-short-term | 1.3 | 1.4 | 0/10 | 4 | 0 | GREEN |
| claude-gainer-tracker | 5.2 | 19.6 | 2/10 | 4 | 1 | FLAKY(2/10),REAL_ERR(1) |
| claudes-test-portfolios | 2.1 | 2.4 | 0/10 | 0 | 2 | REAL_ERR(3) |
| clean-ledger-v2-rebuild | 2.6 | 2.9 | 0/10 | 0 | 0 | GREEN |
| coinglass-scanner | 3.3 | 3.8 | 0/10 | 0 | 2 | REAL_ERR(2) |

### Real issues
- branch-large-file-dup-guard: LATEST RUN = failure (exit code 1), 1/10, 12.7m — investigate (the guard tripped; is it a real duplicate or a false trip?).
- bond-agent: `FRED_API_KEY rejected (HTTP 400 Bad Request)` — FRED API key invalid/rotated; fix secret.
- claude-gainer-tracker: FLAKY 2/10 — intermittent failure, logs show a caught exception (verify cause).

### Caught-exception logs (verify; runs still success — likely handled, treat as leads)
claude-gainer-ml-live, claudes-test-portfolios, bt-backtest-trades-sync (pymysql OperationalError), beta-portfolio-refresh, coinglass-scanner (coingecko rate-limit WARN).

### Benign
blacklist-reconciler (token preflight 403 rate-limit, bypassed by design).

---

## Batch 5 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| commodities-agent | 1.8 | 3.2 | 0/10 | 0 | 0 | GREEN |
| consensus-outcome-tracker | 1.1 | 1.3 | 0/10 | 0 | 0 | GREEN |
| contested-pick-checker | 0.7 | 1.0 | 0/10 | 0 | 0 | GREEN |
| continuous-improvement-monitor | 1.7 | 2.6 | 0/10 | 4 | 0 | GREEN |
| conviction-picks | 1.0 | 1.1 | 0/10 | 0 | 0 | GREEN |
| copy-trader-forward-test | 7.3 | 10.8 | 0/10 | 0 | 0 | NO_CACHE |
| copy-trader-intelligence | 26.6 | 35.3 | 0/10 | 0 | 0 | LONG(26.6m),NO_CACHE |
| copytrader-tracker | 0.9 | 1.1 | 0/10 | 0 | 0 | GREEN |
| correlation-monitor | 3.9 | 22.4 | 1/10 | 4 | 0 | FLAKY(1) |
| cross-aggregator | 2.2 | 2.8 | 0/10 | 4 | 0 | GREEN |
| cross-db-audit | 1.1 | 2.9 | 0/10 | 0 | 0 | GREEN |
| crypto-intraday-sim | 3.8 | 14.1 | 1/10 | 0 | 0 | FLAKY(1) |
| crypto-ml-tracker | 1.0 | 1.2 | 0/10 | 4 | 0 | GREEN |
| crypto-ohlcv-refresh | 9.2 | 12.4 | 0/10 | 4 | 0 | GREEN |
| crypto-smart-picks | 1.2 | 1.9 | 0/10 | 0 | 0 | GREEN |

### Notes
- Mostly GREEN. copy-trader-intelligence avg 26.6m NO cache — KNOWN scrape-bound (95% is scrape step; owner flagged ALREADY_OPTIMIZED, waste 2.1%); caching not the lever.
- correlation-monitor FLAKY 1/10; crypto-intraday-sim FLAKY 1/10 (known: data-commit index-only path, PR #1834 in review).
- copy-trader-forward-test 7.3m no cache (minor).

### Follow-up
- branch-large-file-dup-guard failed run 48213939782: initial grep only hit runner-provisioning lines; needs a step-scoped read (`gh run view --log-failed`) to capture the real exit-1 cause.

---

## Batch 6 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| crypto-test-portfolios | 8.1 | 10.6 | 0/10 | 4 | 0 | GREEN |
| crypto-winner-scan | 1.1 | 8.7 | 1/10 | 0 | 1 | FLAKY(1),REAL_ERR(1) |
| daily-feed-summary | 0.5 | 0.7 | 0/10 | 0 | 0 | GREEN |
| daily-miracle-scan | 0.2 | 0.3 | 1/10 | 0 | 0 | FLAKY(1) |
| daily-picks-snapshot | 0.1 | 0.2 | 2/10 | 0 | 0 | FLAKY(2) |
| daily-prices-yf-refresh | 1.9 | 2.6 | 0/10 | 0 | 0 | GREEN |
| daily-scrutiny-engine | 2.8 | 3.1 | 0/10 | 4 | 0 | GREEN |
| daily-stock-refresh | 0.4 | 0.4 | 0/10 | 0 | 2 | REAL_ERR(7) |
| daily-top-picks-filter | 4.0 | 5.9 | 0/10 | 4 | 0 | GREEN |
| daily_runs | 1.7 | 5.6 | 1/10 | 0 | 0 | FLAKY(1) |
| darwin-evolution | 8.0 | 9.8 | 0/10 | 0 | 0 | NO_CACHE |
| dashboard-pick-trader | 1.1 | 1.9 | 0/10 | 0 | 0 | GREEN |
| data-pipeline-test | 4.8 | 6.6 | 0/10 | 0 | 0 | GREEN |
| db-backup-email | 2.0 | 2.6 | 0/10 | 0 | 1 | REAL_ERR(1) |
| db-freshness-guardian | 0.7 | 0.8 | 0/10 | 4 | 0 | GREEN |

### RESOLVED: branch-large-file-dup-guard failure (run 48213939782) — WORKING AS DESIGNED
The guard legitimately fails (`FAIL_ON_FINDINGS: true`) because it found duplicated LARGE blobs across non-main branches:
- coinglass_strategies/data/coinglass.db ~71 MB x 21 branches (~1423 MB) + more copies on other branches
- meta_strategy/data/meta_strategy.db 24.66 MB x 29 branches (~691 MB)
- alpha_engine/data/expired_picks_archive.json 44.65 MB x 8; docs/strategy_hub/all_trades.json 37 MB x 7; strategies_hub.json 47 MB x 5
Total ~4.5 GB wasted across branches. ACTION (owner): prune stale branches / stop committing .db and large json to non-main branches (gitignore + git rm --cached + gc). Do NOT weaken the guard — the failure is correct.

### Minor / flaky
- crypto-winner-scan FLAKY 1/10 (caught exception), daily-miracle-scan 1/10, daily-picks-snapshot 2/10, daily_runs 1/10 — low-runtime flappers.
- daily-stock-refresh: 7 `##[warning]Import returned HTTP 404` (upstream source missing) — non-fatal warnings.
- darwin-evolution 8m no cache (minor).

---

## Batch 7 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| db-sync-bidirectional | 1.4 | 2.3 | 0/10 | 0 | 0 | GREEN |
| db-sync-to-mirror | 2.7 | 3.4 | 1/10 | 0 | 2 | FLAKY(1),REAL_ERR(2) |
| deals-refresh | 0.4 | 2.9 | 0/10 | 0 | 0 | GREEN |
| decile-separation-test | 0.7 | 1.5 | 0/10 | 0 | 0 | GREEN |
| deploy-battleground-ftp | 1.0 | 1.1 | 0/10 | 0 | 2 | REAL_ERR(2) |
| deploy-findcryptopairs-ftp | 0.9 | 1.2 | 0/10 | 0 | 2 | REAL_ERR(2) |
| deploy-riseoftheclaw | 4.1 | 7.3 | 0/10 | 0 | 0 | GREEN |
| deploy-vetted-picks | 3.5 | 4.4 | 0/10 | 0 | 0 | GREEN |
| discord-bot | 288.9 | 342.2 | 6/10 | 0 | 0 | FLAKY(6),LONG(288.9m),NO_CACHE |
| discord-heartbeat | 1.6 | 9.7 | 0/10 | 0 | 0 | GREEN |
| discord_status | 0.9 | 3.1 | 0/10 | 0 | 0 | GREEN |
| dna-mutation-cycle | 0.6 | 0.8 | 1/10 | 0 | 0 | FLAKY(1) |
| dna_strategy_pipeline | 6.9 | 17.8 | 0/10 | 36 | 0 | GREEN |
| dxy-state-update | 1.3 | 2.5 | 0/10 | 4 | 0 | GREEN |
| dynamic-alpha-engine | 30.0 | 41.1 | 0/10 | 4 | 1 | LONG(30.0m),REAL_ERR(1) |

### Notable
- discord-bot: last-10 main runs show 6/10 fails, avg 288.9m (max 342.2m), latest cancelled, no cache — HISTORY of the heavy long-runner; consistent with it being disabled (.yml.disabled). Confirms why it was turned off.
- dynamic-alpha-engine: avg 30.0m (cache present); one FRED `fredgraph` warning (bond_data_fred) — minor upstream.
- db-sync-to-mirror flaky 1/10; dna-mutation-cycle flaky 1/10 (caught exceptions).
- deploy-battleground-ftp / deploy-findcryptopairs-ftp: caught-exception logs (benign).

### Clean
db-sync-bidirectional, deals-refresh, decile-separation-test, deploy-riseoftheclaw, deploy-vetted-picks, discord-heartbeat, discord_status, dna_strategy_pipeline, dxy-state-update — GREEN.

---

## Batch 8 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| dynamic-universe | 1.0 | 1.2 | 0/10 | 0 | 0 | GREEN |
| edge-decay-check | 0.6 | 0.8 | 0/10 | 0 | 0 | GREEN |
| edge-stability-daily | 1.6 | 2.6 | 0/10 | 4 | 1 | REAL_ERR(1) |
| edge-stability-refresh | 2.3 | 3.6 | 0/10 | 4 | 1 | REAL_ERR(1) |
| ema-retracement-scan | 0.8 | 0.9 | 0/10 | 4 | 0 | GREEN |
| enhanced-ml-crypto | 14.4 | 16.3 | 0/10 | 4 | 0 | GREEN |
| equities-agent | 1.1 | 1.6 | 0/10 | 0 | 0 | GREEN |
| etf-agent | 1.3 | 1.6 | 0/10 | 0 | 0 | GREEN |
| etf-bond-scanner | 3.8 | 5.2 | 0/10 | 8 | 2 | REAL_ERR(2) |
| etf-trend-forward-month-end | 3.5 | 10.2 | 3/10 | 0 | 0 | FLAKY(3) |
| fc-crypto-pro | 0.9 | 1.2 | 0/10 | 0 | 0 | GREEN |
| feature-signals-hourly | 1.9 | 2.4 | 0/10 | 4 | 1 | REAL_ERR(1) |
| feature-stability-check | 2.0 | 10.5 | 1/10 | 0 | 0 | FLAKY(1) |
| feed-health | 0.8 | 1.1 | 0/10 | 0 | 0 | GREEN |
| fetch-movies-v3 | 0.7 | 1.1 | 3/10 | 0 | 0 | FLAKY(3) |

### Flaky
- fetch-movies-v3 FLAKY 3/10; etf-trend-forward-month-end FLAKY 3/10; feature-stability-check 1/10 — investigate intermittent cause.

### Upstream (handled but degraded)
- feature-signals-hourly: `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)` — Binance/Bybit geo-block or outage; run still success (degrades data). Consider fail-loud/skip-counting.

### Warnings / minor
- enhanced-ml-crypto 14.4m (cache present). edge-stability-daily (token 403 rate-limit warn). etf-bond-scanner (FRED warn). edge-stability-refresh (except pass, benign).

---

## Batch 9 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| forex-agent | 2.3 | 6.1 | 0/10 | 0 | 0 | GREEN |
| forex-smart-picks | 1.7 | 2.1 | 0/10 | 0 | 0 | GREEN |
| forward-benchmark-ledger | 2.9 | 4.4 | 3/10 | 0 | 0 | FLAKY(3) |
| forward-ledger-sync | 2.1 | 4.0 | 2/10 | 0 | 1 | FLAKY(2),REAL_ERR(1) |
| forward-observations-ingest | 1.9 | 8.0 | 0/10 | 0 | 2 | REAL_ERR(3) |
| forward-signal-scanner | 19.1 | 22.9 | 0/10 | 0 | 0 | LONG(19.1m),NO_CACHE |
| forward-test-new-strategies | 1.9 | 4.3 | 0/10 | 0 | 0 | GREEN |
| forward-tracking-v2 | 2.2 | 2.6 | 0/10 | 0 | 0 | GREEN |
| forward_test | 1.7 | 4.8 | 0/10 | 0 | 0 | GREEN |
| fred-macro-refresh | 2.5 | 6.6 | 1/10 | 4 | 0 | FLAKY(1) |
| funding-rate-collector | 2.0 | 8.7 | 0/10 | 4 | 0 | GREEN |
| futures-agent | 1.1 | 1.6 | 0/10 | 0 | 0 | GREEN |
| fx-cost-overlap | 10.0 | 14.1 | 0/10 | 0 | 0 | NO_CACHE |
| gainer-predictor | 13.4 | 20.1 | 0/10 | 0 | 0 | NO_CACHE |
| gate-config-emit | 0.7 | 0.9 | 0/10 | 0 | 0 | GREEN |

### Notable
- forward-signal-scanner: avg 19.1m, NO actions/cache — perf/caching opportunity.
- forward-benchmark-ledger FLAKY 3/10; forward-ledger-sync FLAKY 2/10; fred-macro-refresh 1/10.
- fx-cost-overlap 10m no cache; gainer-predictor 13.4m no cache (borderline).
- forward-ledger-sync / forward-observations-ingest 'realerr' hits are timestamped COMMENT lines (# installed it… / # ...404...) — BENIGN (my echo-filter misses timestamp-prefixed comments; verified manually).

### Clean
forex-agent, forex-smart-picks, forward-test-new-strategies, forward-tracking-v2, forward_test, funding-rate-collector, futures-agent, gate-config-emit — GREEN.

---

## Batch 10 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| genome-daily-pipeline | 26.8 | 31.4 | 1/10 | 12 | 2 | FLAKY(1),LONG(26.8m),REAL_ERR(5) |
| genome-evolution | 22.0 | 38.3 | 0/10 | 0 | 0 | LONG(22.0m),NO_CACHE |
| gha-failure-digest | 1.1 | 1.3 | 0/10 | 0 | 2 | REAL_ERR(2) |
| gha-health-audit | 1.9 | 3.9 | 0/10 | 0 | 0 | GREEN |
| gha-quality-framework | 1.8 | 8.0 | 3/10 | 0 | 0 | FLAKY(3) |
| gha-queue-audit | 1.9 | 8.1 | 0/10 | 6 | 0 | GREEN |
| gha-stale-workflows-audit | 3.1 | 3.9 | 0/10 | 0 | 0 | GREEN |
| gha-summary-report | 10.8 | 37.9 | 2/10 | 0 | 0 | FLAKY(2),NO_CACHE |
| gha-workflow-audit | 4.8 | 5.6 | 0/10 | 0 | 0 | GREEN |
| gha-workflow-census | 1.6 | 6.7 | 0/10 | 0 | 0 | GREEN |
| ghcopilot-paper-monitor | 1.0 | 1.2 | 0/10 | 0 | 0 | GREEN |
| goldmine-tracker | 0.4 | 2.6 | 0/10 | 0 | 0 | GREEN |
| growth-stock-screener-daily | 2.9 | 3.9 | 0/10 | 0 | 0 | GREEN |
| h004-backtest | 1.5 | 3.5 | 0/10 | 4 | 0 | GREEN |
| h103-forward-logger | 14.9 | 77.7 | 2/10 | 4 | 0 | FLAKY(2) |

### Real
- genome-daily-pipeline: LATEST RUN = failure (1/10), avg 26.8m — FTP 530 / exchange-block family (PR #1840 target). Confirmed still failing on main.
- gha-failure-digest: `##[error]Commit/push budget 360s exhausted before backoff` — push contention (same family as gha-summary-report).
- h103-forward-logger: FLAKY 2/10, max 77.7m (long outlier) — investigate the slow/failed runs.
- gha-quality-framework: FLAKY 3/10 (known Q8 false-positive on reusable-call jobs + others).
- gha-summary-report: FLAKY 2/10, NO cache, 10.8m (push-contention family).

### Perf / minor
- genome-evolution avg 22.0m NO cache — caching opportunity.

### Clean
gha-health-audit, gha-queue-audit, gha-stale-workflows-audit, gha-workflow-audit, gha-workflow-census, ghcopilot-paper-monitor, goldmine-tracker, growth-stock-screener-daily, h004-backtest.

---

## Batch 11 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| hc-parity | 1.5 | 7.1 | 1/10 | 0 | 0 | FLAKY(1) |
| hierarchical-bayes | 1.2 | 1.4 | 0/10 | 0 | 0 | GREEN |
| hindsight-learner | 3.6 | 4.1 | 0/10 | 0 | 0 | GREEN |
| hoffman-tracker | 1.2 | 6.6 | 0/10 | 0 | 0 | GREEN |
| honest-kill-switch | 1.7 | 6.3 | 0/10 | 0 | 0 | GREEN |
| hourly-master-picks | 0.9 | 1.2 | 0/10 | 0 | 0 | GREEN |
| hub-sync | 0.9 | 1.1 | 0/10 | 0 | 0 | GREEN |
| hyro-bridge-regen | 1.0 | 1.2 | 0/10 | 0 | 1 | REAL_ERR(1) |
| hyro-daily | 3.6 | 4.7 | 0/10 | 0 | 0 | GREEN |
| incidents-enhancements-nightly | 1.5 | 2.7 | 0/10 | 4 | 0 | GREEN |
| incubator-pipeline | 5.7 | 7.3 | 0/10 | 0 | 0 | NO_CACHE |
| incubator-strategies | 1.1 | 1.4 | 0/10 | 0 | 0 | GREEN |
| index-creator-content | 5.3 | 6.5 | 1/10 | 0 | 0 | FLAKY(1),NO_CACHE |
| insider-trades-refresh | 5.3 | 13.3 | 1/10 | 0 | 0 | FLAKY(1),NO_CACHE |
| kalshi-snapshot | 1.1 | 3.1 | 0/10 | 0 | 0 | GREEN |

### Minor / flaky
- hc-parity 1/10; index-creator-content 1/10 (no cache); insider-trades-refresh 1/10 (no cache) — low-runtime flappers.
- incubator-pipeline 5.7m no cache (minor).
- hyro-bridge-regen 'realerr' is a timestamped comment (# ModuleNotFoundError…) — BENIGN.

### Clean
hierarchical-bayes, hindsight-learner, hoffman-tracker, honest-kill-switch, hourly-master-picks, hub-sync, hyro-daily, incidents-enhancements-nightly, incubator-strategies, kalshi-snapshot.

---

## Batch 12 (12) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| kimi-feb172026-live | 2.1 | 3.4 | 0/10 | 4 | 2 | REAL_ERR(45) |
| kimi-goldmine-collector | 2.4 | 3.0 | 0/10 | 0 | 2 | REAL_ERR(2) |
| live-monitor-refresh | 1.0 | 1.0 | 0/10 | 0 | 0 | GREEN |
| live_spike_trading | 15.1 | 15.4 | 0/10 | 6 | 2 | LONG(15.1m),REAL_ERR(56) |
| live_tracker | 1.0 | 1.4 | 0/10 | 0 | 0 | GREEN |
| live_trading | 2.2 | 2.6 | 0/10 | 6 | 2 | REAL_ERR(31) |
| live_trading_canada | 2.1 | 10.3 | 0/10 | 6 | 0 | GREEN |
| low-score-tracker | 1.1 | 1.5 | 0/10 | 4 | 0 | GREEN |
| luxalgo-signals | 2.7 | 11.1 | 0/10 | 0 | 0 | GREEN |
| macd-rsi-m048-shadow-daily | 1.7 | 3.5 | 0/10 | 3 | 0 | GREEN |
| market_beating | 2.7 | 3.3 | 0/10 | 6 | 0 | GREEN |
| master-automation-scheduler | 1.0 | 1.2 | 0/10 | 0 | 1 | REAL_ERR(1) |

### SYSTEMIC: Binance HTTP 451 geo-block from GitHub runners
kimi-feb172026-live (45 warn), live_spike_trading (56 warn), live_trading (31 warn) all log `Binance fapi returned HTTP 451 (geo-block)` WARNINGs. GitHub-hosted runners are US IPs; Binance blocks them. Runs still succeed but futures/prices data is degraded. SYSTEMIC fix: route Binance calls via a non-US proxy/endpoint or mark those data paths best-effort and stop treating 451 as retryable. Affects every Binance-futures consumer.

### Real
- kimi-goldmine-collector: log says `consolidated_picks.php is gone from the host` — missing host endpoint/file; fix or repoint.

### Minor
- live_spike_trading ~15m (plus geo-block). master-automation-scheduler 'realerr' is a comment (benign).

### Clean
live-monitor-refresh, live_tracker, live_trading_canada, low-score-tracker, luxalgo-signals, macd-rsi-m048-shadow-daily, market_beating.

---

## Batch 13 (15) — 2026-12-09
| workflow | avg | max | fails | cache | realerr | flags |
|---|---|---|---|---|---|---|
| master-picks-health | 0.7 | 0.8 | 7/10 | 0 | 0 | FLAKY(7) |
| mega-mutation-tracker | 1.1 | 1.4 | 0/10 | 4 | 0 | GREEN |
| meme-scanner | 0.8 | 1.1 | 0/10 | 0 | 0 | GREEN |
| meme-scanner-v2 | 0.7 | 1.1 | 3/10 | 0 | 2 | FLAKY(3),REAL_ERR(2) |
| mercury2-retrain | 15.3 | 25.8 | 1/10 | 0 | 1 | FLAKY(1),LONG(15.3m),NO_CACHE,REAL_ERR(1) |
| mercury2-scan | 2.7 | 3.2 | 0/10 | 0 | 0 | GREEN |
| meta-strategy | 1.8 | 3.1 | 0/10 | 4 | 0 | GREEN |
| mirror-site | 28.8 | 41.5 | 0/10 | 6 | 0 | LONG(28.8m) |
| missed-opportunity-scan | 0.9 | 1.1 | 0/10 | 0 | 0 | GREEN |
| ml-battleground-f | 0.8 | 1.1 | 0/10 | 0 | 0 | GREEN |
| ml-battleground-retrain | 1.5 | 1.8 | 3/10 | 9 | 0 | FLAKY(3) |
| ml-feedback-loop | 1.5 | 6.7 | 0/10 | 0 | 0 | GREEN |
| ml-feedback-retrain | 1.9 | 3.4 | 0/10 | 4 | 0 | GREEN |
| ml-forward-test | 1.8 | 6.2 | 0/10 | 4 | 0 | GREEN |
| ml-gatekeeper-train-ab | 3.3 | 8.6 | 0/10 | 0 | 0 | GREEN |

### Real
- master-picks-health: FLAKY 7/10 (latest success) — severe intermittent; duplicate-PYTHONPATH/lint family; investigate.
- meme-scanner-v2: FLAKY 3/10, LATEST=failure, `##[error] data_freshness is not fresh - the scanner is not up` — liveness gate (PR #1838 area) still failing.
- mercury2-retrain: 1/10, 15.3m no cache; `Rebase failed or timed out... trying merge` (push contention).
- ml-battleground-retrain: FLAKY 3/10.

### Perf
- mirror-site: avg 28.8m (max 41.5m), cache present — long but cached.


---

## Batch 14 (15) — 2026-12-09 — METHOD: unauthenticated API metrics (REST auth core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| ml-health-monitor | 0.6 | 0.8 | 0/10 | success |
| ml-model-autotraining | 4.8 | 7.3 | 0/10 | success |
| ml-monthly-retrain | 38.6 | 51.5 | 1/10 | success |
| ml-staleness-watchdog | 0.6 | 0.9 | 0/10 | success |
| ml-strategy-reviver | 0.7 | 1.0 | 0/10 | success |
| model-picks-emission | 2.5 | 6.8 | 0/10 | success |
| momentum-catcher | 1.2 | 1.4 | 0/10 | success |
| momentum-scanner | 1.3 | 2.5 | 0/10 | success |
| momentum-tracker | 0.7 | 0.9 | 0/10 | success |
| money-ready-snapshot | 4.5 | 10.8 | 1/10 | success |
| monthly-calibrator-refit | 1.3 | 4.6 | 0/10 | success |
| monthly-tournament | 1.9 | 5.1 | 1/10 | success |
| multi-asset-scanner | 2.7 | 3.9 | 0/10 | success |
| mutation-analysis-report | 0.9 | 4.0 | 0/10 | success |
| mutation-lab | 3.7 | 17.4 | 0/10 | success |

- ml-monthly-retrain: avg 38.6m (max 51.5m), 1/10 fails — LONG runtime (perf).
- money-ready-snapshot 1/10; monthly-tournament 1/10. Rest GREEN at metrics level.
- CAVEAT: durations+fails+conclusions only; run-log detail (cache/errors/false-success) pending authenticated REST.

---

## Batch 15 (15) — 2026-12-09 — METHOD: unauthenticated metrics (auth REST core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| mutation-lifecycle-runner | 0.5 | 0.6 | 0/10 | success |
| mysql-stale-picks-resolver | 2.0 | 3.0 | 0/10 | success |
| mysql-trading-sync | 3.8 | 7.1 | 0/10 | success |
| news-video-healthcheck | 3.6 | 16.6 | 1/10 | success |
| non-crypto-ab-test | 2.2 | 10.3 | 1/10 | success |
| now-scanner | 3.4 | 3.7 | 0/10 | success |
| obi-snapshot | 2.0 | 9.1 | 1/10 | success |
| operator-review-today | 2.3 | 6.3 | 0/10 | success |
| ops-log-audit | 0.5 | 0.6 | 0/10 | success |
| optimize-score-thresholds | 1.1 | 5.5 | 1/10 | success |
| outcome-resolver | 4.7 | 5.1 | 0/10 | success |
| overnight-mutations | 3.5 | 4.7 | 1/10 | success |
| paper-pilot-daily | 0.7 | 0.8 | 0/10 | success |
| parquet-ingest | 1.8 | 5.7 | 0/10 | success |
| pead-shadow-collector | 7.3 | 18.8 | 0/10 | success |

- 1/10 flappers: news-video-healthcheck, non-crypto-ab-test, obi-snapshot, optimize-score-thresholds, overnight-mutations. Nothing LONG. pead-shadow-collector 7.3m avg.
- CAVEAT: metrics only; run-log detail pending auth REST.

---

## Batch 16 (14) — 2026-12-09 — METHOD: unauthenticated metrics (auth REST core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| peer-claim-verification | 3.1 | 13.3 | 0/10 | success |
| penny-skyrocket-runner | 1.2 | 1.5 | 0/10 | success |
| penny-stock-picks | 7.1 | 11.6 | 0/10 | success |
| pick-data-quality-gate | 0.5 | 0.7 | 0/10 | success |
| pick-funnel-nightly | 1.5 | 2.1 | 0/10 | success |
| pick-monitor-30min | 0.9 | 1.2 | 0/10 | success |
| picks-now-live-pnl | 10.3 | 19.3 | 0/10 | None |
| picks-now-refresh | 15.6 | 23.2 | 0/10 | success |
| picks_dispatch | 2.1 | 11.6 | 0/10 | success |
| poc-picks-checkpoint | 2.8 | 6.2 | 0/10 | success |
| pod-emission-audit | 0.7 | 0.8 | 0/10 | success |
| pod-h201-forward-clock | 2.4 | 10.0 | 0/10 | success |
| polymarket-signals | 7.6 | 11.9 | 0/10 | success |
| populate-alpha-macro-daily | 1.1 | 1.6 | 0/10 | success |

- All latest success; picks-now-refresh 15.6m avg (LONG, minor). Nothing else flagged.

---

## Batch 17 (12) — 2026-12-09 — METHOD: unauthenticated metrics (auth core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| portfolio-tracker | 1.2 | 1.5 | 0/10 | success |
| portfolio-trackers | 3.5 | 3.9 | 0/10 | success |
| pre-spike-scan | 1.6 | 5.4 | 0/10 | success |
| prediction-market-agents | 2.9 | 3.1 | 0/10 | success |
| prediction-quality-tracker | 1.0 | 1.1 | 0/10 | success |
| proven-strategies-scanner | 4.1 | 4.5 | 0/10 | success |
| provenance-verify | 1.0 | 1.2 | 0/10 | success |
| prune-strategy-performance | 0.5 | 0.6 | 0/10 | success |
| qa-market-validation | 11.1 | 23.1 | 1/10 | success |
| quan-engine-live | 2.2 | 2.4 | 0/10 | success |
| quant-auditor-deep-nightly | 1.2 | 5.2 | 0/10 | success |
| quick-guess-ml | 2.6 | 6.3 | 0/10 | success |

- All latest success; qa-market-validation 1/10 (known NEEDS_OWNER perf). Rest GREEN.

---

## Batch 18 (12) — 2026-12-09 — METHOD: unauthenticated metrics (auth core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| rapid-validation-CLAUDECODE_Feb152026 | 1.0 | 4.5 | 0/10 | success |
| realtime-challenge | 0.9 | 1.0 | 0/10 | success |
| recommended-portfolio | 2.1 | 5.9 | 0/10 | success |
| refresh-creator-updates | 15.6 | 18.3 | 0/10 | success |
| refresh-top-movies | 1.4 | 5.2 | 0/10 | success |
| regime-detector | 1.1 | 1.7 | 0/10 | success |
| regime-terminal | 2.7 | 3.2 | 0/10 | success |
| research-orchestrator | 3.4 | 15.4 | 0/10 | success |
| riseoftheclaw-weekly-backtest | 2.0 | 4.2 | 1/10 | success |
| robust-edge-miner | 2.7 | 5.2 | 0/10 | success |
| rsi5070-forward-snapshot | 3.6 | 5.3 | 0/10 | success |
| schema-drift-audit | 0.6 | 0.6 | 0/10 | success |

- All latest success; refresh-creator-updates 15.6m (minor LONG); riseoftheclaw-weekly-backtest 1/10.

---

## Batch 19 (8) — 2026-12-09 — METHOD: unauthenticated metrics (auth core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| schema-drift-watchdog | 0.9 | 4.0 | 0/10 | success |
| scrape-events | 2.6 | 5.3 | 0/10 | success |
| sec-edgar-fetch | 0.5 | 0.6 | 0/10 | success |
| secret-rotation-reminder | 1.0 | 4.5 | 0/10 | success |
| secret-scan | 2.6 | 3.2 | 0/10 | success |
| self_optimizing_trading | 3.7 | 10.6 | 0/10 | success |
| send-accountability-reminders | 1.2 | 8.6 | 0/10 | success |
| sidecar-status-update | 1.6 | 10.1 | 1/10 | success |

- All latest success; sidecar-status-update 1/10. Rest GREEN.

---

## Batch 20 (14) — 2026-12-09 — METHOD: unauthenticated metrics (auth core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| sign-coherence-gate | 1.3 | 1.6 | 1/10 | success |
| signal-engine | 3.8 | 7.9 | 0/10 | success |
| signal-integrator | 2.1 | 2.8 | 0/10 | success |
| signal-quality-monitor | 1.7 | 2.0 | 0/10 | success |
| signal-recorder | 2.5 | 3.1 | 0/10 | success |
| signal_tracking | 2.8 | 3.3 | 0/10 | success |
| simulation-picks-resolver | 2.2 | 13.4 | 0/10 | success |
| skyrocket-detector | 3.5 | 4.7 | 0/10 | success |
| sleeve-daily | 1.6 | 9.6 | 0/10 | success |
| smart-money-tracker | 1.0 | 1.3 | 0/10 | success |
| smart-picks-tracker | 1.4 | 1.7 | 0/10 | success |
| social-prediction-tracker | 6.9 | 10.0 | 0/10 | success |
| social_investigation | 0.8 | 1.4 | 0/10 | success |
| specialized-scanners | 3.8 | 4.3 | 0/10 | success |

- All latest success; sign-coherence-gate 1/10. Rest GREEN.

---

## Batch 21 (14) — 2026-12-09 — METHOD: unauthenticated metrics (auth core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| spike-scanner | 0.6 | 0.7 | 0/10 | success |
| spy-data-refresh | 1.1 | 2.7 | 0/10 | success |
| stale-branch-cleanup | 6.7 | 19.0 | 0/10 | success |
| statistical_validation | 2.7 | 7.5 | 0/10 | success |
| stock-picks-writer | 0.6 | 0.7 | 0/10 | success |
| stocks-daily | 1.4 | 3.3 | 0/10 | success |
| stocks-daily-stocksunify | 1.3 | 1.6 | 0/10 | success |
| stocksunify2-ledger-port | 3.2 | 10.6 | 3/10 | success |
| stocksunify2-pull | 2.1 | 3.2 | 0/10 | success |
| strategy-exploration | 30.0 | 63.5 | 2/10 | success |
| strategy-forward-tester | 1.3 | 1.4 | 0/10 | success |
| strategy-funnel-hourly | 2.2 | 2.5 | 0/10 | success |
| strategy-health-monitor | 3.1 | 10.5 | 0/10 | success |
| strategy-health-report | 0.6 | 0.8 | 0/10 | success |

- stocksunify2-ledger-port 3/10; strategy-exploration 2/10 + 30m (known). Rest GREEN.

---

## Batch 22 (27) — 2026-12-09 — METHOD: unauthenticated metrics (auth core=0; LOGS PENDING)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| strategy-hub-db-publish | 1.6 | 1.8 | 0/10 | success |
| strategy-perf-by-class-rebuild | 1.3 | 1.6 | 0/10 | success |
| strategy-tribunal | 1.8 | 9.2 | 0/10 | success |
| sustained-gainer-scan | 0.8 | 1.0 | 0/10 | success |
| swarm-janitor | 0.6 | 0.6 | 0/10 | success |
| swarm-pick-review | 2.1 | 2.5 | 0/10 | success |
| swarm-sync-v2 | 0.6 | 0.7 | 0/10 | success |
| swing_screener_daily | 2.4 | 3.2 | 0/10 | success |
| system-health-check | 1.0 | 1.2 | 0/10 | success |
| taste-profile-scan | 10.0 | 22.0 | 1/10 | success |
| test-portfolios | 0.9 | 1.1 | 0/10 | success |
| top-gainers-scan | 1.0 | 1.1 | 0/10 | success |
| torontoevent-algorithm-refresh | 5.8 | 29.2 | 1/10 | success |
| torontoevent-backtest-and-deploy | 4.5 | 9.3 | 2/10 | failure |
| torontoevent-deploy-riseoftheclaw | 4.8 | 9.0 | 1/10 | success |
| torontoevent-goldmine-tracker | 0.5 | 3.8 | 0/10 | success |
| torontoevent-rapid-validation | 0.8 | 0.9 | 0/10 | success |
| torontoevent-spike-scanner | 1.5 | 9.6 | 0/10 | success |
| track-quick-picks | 0.1 | 0.1 | 0/10 | success |
| traditional-test-portfolios | 2.8 | 16.2 | 1/10 | success |
| tv-paper-tpsl-watchdog | 0.6 | 0.8 | 0/10 | success |
| tv-strategy-scanner | 0.9 | 2.4 | 0/10 | success |
| ueps-pick-runner | 13.3 | 16.6 | 0/10 | success |
| universe-expander | 2.1 | 8.4 | 0/10 | success |
| update-creator-news | 5.0 | 5.0 | 0/10 | success |
| validate-hf-asset-class | 0.8 | 0.9 | 0/10 | success |
| value_resolver_quarterly | 9.1 | 18.0 | 0/10 | success |

- torontoevent-backtest-and-deploy: 2/10, LATEST=failure — FTP sibling no-socket-timeout (PR #1844). Real, failing now.
- 1/10 flappers: torontoevent-algorithm-refresh, torontoevent-deploy-riseoftheclaw, traditional-test-portfolios, taste-profile-scan.
- ueps-pick-runner 13.3m (borderline). Rest GREEN.

---

## Batch 23 (2 of last) — 2026-12-09 — unauthenticated metrics (quota hit)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| value_screener_weekly | 16.7 | 30.3 | 2/10 | success |
| verified-pilot-daily | 2.0 | 4.0 | 0/10 | success |

- value_screener_weekly: 2/10, 16.7m (flaky+long). verified-pilot-daily GREEN.
- REMAINING 11 blocked by unauth 403: volatile-alt-scanner, walk-forward-backtest, weekly-filter, weekly-scorecard, weekly-stock-simulation, weekly-strategy-scorecard, weekly_score_quartile_spread, what-worked-insights, winner-pattern-scanner, worldclass-intelligence, worldclass-pipeline.

---

## Batch 24 (11, final) — 2026-12-09 — METHOD: unauthenticated metrics (scheduled sweep COMPLETE 336/336)

| workflow | avg | max | fails | lat |
|---|---|---|---|---|
| volatile-alt-scanner | 0.6 | 1.0 | 0/10 | success |
| walk-forward-backtest | 8.8 | 19.9 | 1/10 | success |
| weekly-filter | 1.6 | 8.0 | 0/10 | success |
| weekly-scorecard | 1.5 | 5.4 | 1/10 | success |
| weekly-stock-simulation | 1.8 | 15.7 | 1/10 | failure |
| weekly-strategy-scorecard | 5.7 | 9.1 | 0/10 | success |
| weekly_score_quartile_spread | 1.9 | 7.1 | 0/10 | success |
| what-worked-insights | 1.3 | 6.3 | 0/10 | success |
| winner-pattern-scanner | 1.5 | 1.6 | 0/10 | success |
| worldclass-intelligence | 4.3 | 5.8 | 0/10 | success |
| worldclass-pipeline | 7.9 | 10.8 | 0/10 | success |

- weekly-stock-simulation: LATEST=failure (1/10). walk-forward-backtest 1/10; weekly-scorecard 1/10. Rest GREEN (worldclass-intelligence/pipeline green).


## MILESTONE 2026-12-09
Scheduled-workflow sweep COMPLETE at metrics level: 336/336. Batches 14-24 are metrics-only (durations/fails/conclusions) because shared auth REST was starved; LOG-LEVEL pass (cache/errors/false-success) for those is the remaining work, now possible with auth restored.

## weekly-stock-simulation failure root cause (run 48003882263)
Data source URL returns HTTP 404 'Object not found!' -> batch 0 aborts ('0 combos tested, run is not a complete simulation'). Real upstream/data-path break; fix the 404 source URL. (log-verified)

## LOG-DETAIL BACKFILL — risk rows from metrics-only batches (2026-12-09)
Log-level re-review (clean signals: ##[error]/Traceback/fatal/ModuleNotFoundError/HTTP4-5xx; echo+comment filtered) of 16 risk rows:
- 13/16 CLEAN at log level (0 real error signals) — their metric flags were 1/10 flappers with no error text. (money-ready-snapshot, monthly-tournament, riseoftheclaw-weekly-backtest, sidecar-status-update, sign-coherence-gate, stocksunify2-ledger-port, torontoevent-algorithm-refresh, traditional-test-portfolios, taste-profile-scan, value_screener_weekly, walk-forward-backtest, weekly-scorecard)
- UPSTREAM: Yahoo Finance `quoteSummary` HTTP 404 ({"result":null,"error":"Not Found"}) — handled per-symbol (run still success). ml-monthly-retrain x2; torontoevent-deploy-riseoftheclaw x1; **picks-now-refresh x211** (heavy data degradation — many symbols not found). Recommend: validate/skip unknown symbols + fail-loud or count skipped symbols.
- refresh-creator-updates: 'Error 500' hits are source-code echo — BENIGN.
LESSON (repeat): metric fail%/runtime overstates defects; confirm with log signals before flagging.

## FALSE-SUCCESS SCAN — batch 1 (15 active commit/deploy/data workflows) 2026-12-09
Signals: ##[error]/Traceback/Permission denied/Nothing to push/command not found/ModuleNotFoundError/fatal:/remote: error (comments+echo filtered).
- 15/15 CLEAN (no false-success). 14 truly clean; worldclass-pipeline's 'ModuleNotFoundError' is a timestamp-PREFIXED comment (# ...) = benign (detector should strip leading timestamp before '# ' check).
- Caching where expected: worldclass-pipeline 16 cache lines, signal_tracking 10, ueps-pick-runner/winner-pattern-scanner/signal-recorder 4-6. Else no cache but low runtime.
- Detector improvement: strip leading 'YYYY-..Z ' before deciding a line is a comment.

## FALSE-SUCCESS SCAN — batch 2 (15) 2026-12-09 — REAL FALSE-SUCCESS FOUND
- **alpha-engine-fast (run 48418005864, success)**: `[WARN] premiumIndex from fapi1/fapi2.binance.com failed: Expecting value` then `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)` and `No data retrieved. Exiting.` — yet job concludes SUCCESS (falls back to feature_signals picks). premiumIndex/funding data is silently absent. Recommend: fail-loud or emit a degraded/failed data status; do not exit 0.
- **alpha-engine-live (run 48420385596, success)**: a `Traceback (most recent call last)` from `alpha_engine/cycle_metrics_runner.py` (`result = run_func()` ... caret) appears in the log while the job is green — metrics runner errored but did not fail the job (false-success-ish). Investigate the exception and make the step fail on it.
- 2hour_challenge: known (Binance 451, long) — not new.
- ai-tournament-pipeline: skipped (cron) = expected. actions-failure-guardian & ai-tournament-price-tracker: IN_PROGRESS (active now).
- Others clean (ab_analysis, academic-strategies-daily, adaptive-trust-tuner, ai-leaderboard-freshness, ai-model-portfolios-daily, algorithm-competition-refresh, alpha-engine-daily-picks, alpha-engine-etf, alpha-equity-breakout).

## FALSE-SUCCESS SCAN — batch 3 (15) 2026-12-09
- **audit-dashboard (run 48396214860, success)**: sklearn GradientBoosting raises `ValueError: y contains 1 class after sample_weight trimmed classes with zero weights, while a minimum of 2 classes are required` — an ML training step errors but the job stays green (false-success-ish). Guard: skip training when the label slice has <2 classes. (Plus its known flaky/long 141m + parallel-FTP/timeout issues.)
- analyst-tracker: 'Nothing to push - local HEAD matches origin/main' = BENIGN (no changes).
- Others clean: alpha-gainer-capture, alpha-quant-stack, alpha-trend-catcher, alpha-verify-predictions, alpha-weekly-validation, anti-overfit-gate, asset-class-freshness-watchdog, asterdex-paper-trading, audit-drift-telemetry, audit-frontend-manifest, audit-hourly-update, audit-impact-tracker, audit3-denylist-watchdog.

## FALSE-SUCCESS SCAN — batch 4 (15) 2026-12-09
- 15/15 CLEAN. audit3-ledger's 'ModuleNotFoundError' hit = timestamped comment (# ...) benign; backfill 'Nothing to push' benign.
- Note: auto-shutdown-monitor latest run now clean (earlier pymysql TypeError was on an older run).
- Caching present: autonomous_trading 6, baby-strat-forward-paper 6, backfill 4, backtest-and-deploy 4.
- Clean: audit3-evidence/health/ledger, auto-retire-daily, auto-shutdown-monitor, automated-reporting, autonomous_trading, baby-strat-forward-paper, backfill, backfill-features, backtest-and-deploy, backtest-trades-import, backup-verify, battle_test, benchmark-comparison.

## FALSE-SUCCESS SCAN — batch 5 (15) 2026-12-09 — 2 REAL
- **claude-gainer-ml-live (run 48420280511, success)**: STRONG false-success. Log: `[WARN] data_fetcher.py not found - using legacy CoinGecko mode`; `...sh: line 2: scanner: command not found`; `No claude_performance.json found`; `Synced 0 active picks`; `Wrote 0 resolved picks`. The ML scanner literally never ran, produced ZERO picks, yet the job is green. FIX: the invoked `scanner` command/path is wrong and data_fetcher.py is missing; make the step fail when it produces 0 picks / command not found.
- **cftc-cot-refresh (success)**: `fatal: No url found for submodule path '.kb/harvest-merge' in .gitmodules` — broken submodule config (warning swallowed). FIX: add the URL or remove the submodule entry; don't let submodule init fail silently.
- branch-large-file-dup-guard: FAIL = by design (branch bloat) - known.
- Others clean: beta-portfolio-refresh, blacklist-reconciler, bond-agent, breakout-arena, bt-backtest-trades-sync, buy-now-analysis, check-streamer-status, claude-gainer-short-term, claude-gainer-tracker, claudes-test-portfolios, clean-ledger-v2-rebuild, coinglass-scanner.

## FALSE-SUCCESS SCAN — batch 6 (15) 2026-12-09
- 15/15 CLEAN. Caching present: copy-trader-intelligence 6, continuous-improvement-monitor/correlation-monitor/cross-aggregator/crypto-ml-tracker/crypto-ohlcv-refresh 4.
- Clean: commodities-agent, consensus-outcome-tracker, contested-pick-checker, continuous-improvement-monitor, conviction-picks, copy-trader-forward-test, copy-trader-intelligence, copytrader-tracker, correlation-monitor, cross-aggregator, cross-db-audit, crypto-intraday-sim, crypto-ml-tracker, crypto-ohlcv-refresh, crypto-smart-picks.

## FALSE-SUCCESS SCAN — batch 7 (15) 2026-12-09 — 1 real
- **daily-stock-refresh (success)**: import step fetches a URL that returns an HTML `<h2>Error 404</h2>` page (also `##[warning]Import returned HTTP 404`) — the stock import silently fails, run is green. FIX: correct the 404 import source URL and treat import failure as loud.
- Others clean: crypto-test-portfolios, crypto-winner-scan, daily-feed-summary, daily-miracle-scan, daily-picks-snapshot, daily-prices-yf-refresh, daily-scrutiny-engine, daily-top-picks-filter, daily_runs, darwin-evolution, dashboard-pick-trader, data-pipeline-test, db-backup-email, db-freshness-guardian.

## FALSE-SUCCESS SCAN — batch 8 (15) 2026-12-09 — 1 real
- **deploy-vetted-picks (success)**: `fatal: pathspec 'signal_aggregator/data/master_picks_history.json' did not match any file(s) known to git` — the commit tried to stage a MISSING file and the run still concluded success (the artifact was not committed). FIX: correct the path / generate the file before add, and fail on pathspec error.
- deploy-riseoftheclaw: Yahoo quoteSummary 404 (handled, known upstream data).
- discord-bot: cancelled (disabled/heavy - known).
- Others clean: db-sync-bidirectional, db-sync-to-mirror, deals-refresh, decile-separation-test, deploy-battleground-ftp, deploy-findcryptopairs-ftp, discord-heartbeat, discord_status, dna-mutation-cycle, dna_strategy_pipeline, dxy-state-update, dynamic-alpha-engine.

## FALSE-SUCCESS SCAN — batch 9 (15) 2026-12-09
- 15/15 CLEAN. feature-signals-hourly's Yahoo `quoteSummary` 404 is the known handled upstream data case (not a new defect).
- Clean: dynamic-universe, edge-decay-check, edge-stability-daily/refresh, ema-retracement-scan, enhanced-ml-crypto, equities-agent, etf-agent, etf-bond-scanner, etf-trend-forward-month-end, fc-crypto-pro, feature-signals-hourly, feature-stability-check, feed-health, fetch-movies-v3.

## FALSE-SUCCESS SCAN — batch 10 (15) 2026-12-09
- 15/15 CLEAN. forward-ledger-sync & forward-observations-ingest hits are timestamped COMMENT lines (# installed it... / # ...404...) = benign.
- Clean: forex-agent, forex-smart-picks, forward-benchmark-ledger, forward-ledger-sync, forward-observations-ingest, forward-signal-scanner, forward-test-new-strategies, forward-tracking-v2, forward_test, fred-macro-refresh, funding-rate-collector, futures-agent, fx-cost-overlap, gainer-predictor, gate-config-emit.

## FALSE-SUCCESS SCAN — batch 11 (15) 2026-12-09
- genome-daily-pipeline: FAIL = known FTP 530 (not new).
- gha-failure-digest: success but `##[error]Commit/push budget 360s exhausted before backoff; aborting` — known push-contention family (retry budget).
- h004-backtest: Yahoo quoteSummary 404 (known handled).
- Clean: genome-evolution, gha-health-audit, gha-quality-framework, gha-queue-audit, gha-stale-workflows-audit, gha-summary-report, gha-workflow-audit, gha-workflow-census, ghcopilot-paper-monitor, goldmine-tracker, growth-stock-screener-daily, h103-forward-logger.

## FALSE-SUCCESS SCAN — batch 12 (15) 2026-12-09
- 15/15 CLEAN (hyro-bridge-regen hit is a timestamped comment = benign).
- Clean: hc-parity, hierarchical-bayes, hindsight-learner, hoffman-tracker, honest-kill-switch, hourly-master-picks, hub-sync, hyro-bridge-regen, hyro-daily, incidents-enhancements-nightly, incubator-pipeline, incubator-strategies, index-creator-content, insider-trades-refresh, kalshi-snapshot.

## FALSE-SUCCESS SCAN — batch 13 (15) 2026-12-09 — 1 real
- **live_spike_trading (success)**: `fatal: pathspec 'spike_trading_results.json' did not match any files` — commit skips a MISSING artifact, job green (same pattern as deploy-vetted-picks). FIX: generate the file before add / fail on pathspec error.
- kimi-goldmine-collector: '# consolidated_picks.php is gone from the host (HTTP 404)' = comment/known host-missing (already flagged). master-automation-scheduler '# import ... ModuleNotFoundError' = timestamped comment, benign.
- Others clean: kimi-feb172026-live, live-monitor-refresh, live_tracker, live_trading, live_trading_canada, low-score-tracker, luxalgo-signals, macd-rsi-m048-shadow-daily, market_beating, master-picks-health, mega-mutation-tracker, meme-scanner.

## FALSE-SUCCESS SCAN — batch 14 (15) 2026-12-09
- meme-scanner-v2: FAIL = known data_freshness gate (PR #1838).
- missed-opportunity-scan: '[WARN] All Binance endpoints failed, trying CoinGecko fallback' — Binance geo-block, handled via fallback (by design, not false success). ml-monthly-retrain: Yahoo 404 (known).
- Clean: mercury2-retrain, mercury2-scan, meta-strategy, mirror-site, ml-battleground-f, ml-battleground-retrain, ml-feedback-loop, ml-feedback-retrain, ml-forward-test, ml-gatekeeper-train-ab, ml-health-monitor, ml-model-autotraining.

## FALSE-SUCCESS SCAN — batch 15 (15) 2026-12-09 — 1 already-fixed
- **ml-strategy-reviver (run 48417808309, 22:14)**: `active_picks.json: Permission denied` + `Nothing to push` (the git-add-split + ||true bug) — BUT PR **#1850 MERGED 23:34Z** (after that run) fixes exactly this. => RESOLVED by #1850; the failing run predates the merge. Re-check a post-merge run to confirm.
- mysql-stale-picks-resolver: Yahoo quoteSummary 404 (known handled).
- Clean: ml-staleness-watchdog, model-picks-emission, momentum-catcher/scanner/tracker, money-ready-snapshot, monthly-calibrator-refit, monthly-tournament, multi-asset-scanner, mutation-analysis-report, mutation-lab, mutation-lifecycle-runner, mysql-trading-sync.

## FALSE-SUCCESS SCAN — batch 16 (15) 2026-12-09 — maintenance 404s
- **news-video-healthcheck (success)**: 18x `[WARN] <stream> live stream: HTTP 404` — dead/rotated media stream URLs; run green. Maintenance: refresh stream source URLs (not a code defect).
- **penny-stock-picks (success)**: `[penny_picks] WARNING: store_picks: HTTP 404 - trea...` — store_picks endpoint 404 (upstream path). Check endpoint.
- Known: pead-shadow-collector (yfinance 404), penny-skyrocket-runner (Yahoo 404), peer-claim-verification (SKIP = benign).
- Clean: non-crypto-ab-test, now-scanner, obi-snapshot, operator-review-today, ops-log-audit, optimize-score-thresholds, outcome-resolver, overnight-mutations, paper-pilot-daily, parquet-ingest.

## FALSE-SUCCESS SCAN — batch 17 (15) 2026-12-09
- **picks-now-live-pnl: CANCELLED** (`##[error]The operation was canceled.`) — investigate cause (concurrency cancel vs timeout).
- picks-now-refresh: Yahoo quoteSummary 404 x211 (known). poc-picks-checkpoint: Traceback in an OLD run (2026-11-26) — stale, low prio. polymarket-signals: IN_PROGRESS now.
- Clean: pick-data-quality-gate, pick-funnel-nightly, pick-monitor-30min, pod-emission-audit, pod-h201-forward-clock, populate-alpha-macro-daily, portfolio-tracker(s), pre-spike-scan, prediction-market-agents, prediction-quality-tracker.

## FALSE-SUCCESS SCAN — batch 18 (15) 2026-12-09 — 1 real
- **refresh-top-movies (run 48377869595, success)**: `could not create workflow dispatch event: HTTP 422: Cannot trigger a 'workflow_dispatch' on a disabled workflow` → step exits 1, job green. It dispatches a DISABLED workflow; the dispatch silently fails. FIX: point to the enabled workflow (or re-enable it) and fail loud on dispatch failure.
- Clean: proven-strategies-scanner, provenance-verify, prune-strategy-performance, qa-market-validation, quan-engine-live, quant-auditor-deep-nightly, quick-guess-ml, rapid-validation-CLAUDECODE, realtime-challenge, recommended-portfolio, refresh-creator-updates, regime-detector, regime-terminal, research-orchestrator.

## FALSE-SUCCESS SCAN — batch 19 (15) 2026-12-09 — 2 real
- **self_optimizing_trading (success)**: `fatal: pathspec 'performance_history.json' did not match any files` — missing-file commit skipped, job green. THIRD instance of this pattern (with deploy-vetted-picks, live-spike-trading) => shared `git add <generated file> || true` bug; make git add fail-loud and ensure the file is generated.
- **rsi5070-forward-snapshot (success)**: `line 3: -: command not found` and `line 3: None: command not found` — a value ('-'/'None') interpolated from Python into bash and executed as a command; error swallowed, run continues (n:460). FIX: quote/validate the interpolated value; fail on non-zero.
- Clean: riseoftheclaw-weekly-backtest, robust-edge-miner, schema-drift-audit/watchdog, scrape-events, sec-edgar-fetch, secret-rotation-reminder, secret-scan, send-accountability-reminders, sidecar-status-update, sign-coherence-gate, signal-engine, signal-integrator.

## FALSE-SUCCESS SCAN — batch 20 (15) 2026-12-09 — pathspec family 4th
- **statistical_validation (success)**: `fatal: pathspec 'statistical_validation.log' did not match any files` — 4TH missing-file git-add instance (with deploy-vetted-picks, live-spike-trading, self_optimizing_trading). CONFIRMED SYSTEMIC: shared commit pattern does `git add <generated-file> || true`; when the file isn't produced it silently skips. FIX (one place): make the commit helper fail-loud on pathspec, and assert the artifact exists before add.
- simulation-picks-resolver: Yahoo 404 (known).
- Clean: signal-quality-monitor, skyrocket-detector, sleeve-daily, smart-money-tracker, smart-picks-tracker, social-prediction-tracker, social_investigation, specialized-scanners, spike-scanner, spy-data-refresh, stale-branch-cleanup, stocks-daily, stocks-daily-stocksunify.

## FALSE-SUCCESS SCAN — batch 21 (final 36) 2026-12-09 => SWEEP COMPLETE 336/336
Real (not previously known):
- **verified-pilot-daily**: `fatal: pathspec 'verified_strategies/paper_pilot/crypto_wf_hyro_state.json' ...` = 5TH missing-file git-add instance (systemic).
- **weekly-strategy-scorecard**: `fatal: unable to access 'https://github.com/eltonaguiar/findtorontoev...'` (git fetch/push network/cred) yet success -> investigate (likely transient; make it fail/retry-loud).
- **track-quick-picks**: `Quick Picks page: HTTP 404` — the page it validates returns 404.
Known: torontoevent-backtest-and-deploy (FAIL, FTP + Yahoo404), weekly-stock-simulation (FAIL 404), torontoevent-deploy-riseoftheclaw (Yahoo404), worldclass-intelligence (# comment benign).
Clean: stocksunify2-*, strategy-* (all), sustained-gainer-scan, swarm-*, swing_screener_daily, system-health-check, taste-profile-scan, test-portfolios, top-gainers-scan, torontoevent-algorithm-refresh/goldmine/rapid-validation, traditional-test-portfolios, tv-*, value_screener_weekly, volatile-alt-scanner, walk-forward-backtest, weekly-scorecard.

## MILESTONE 2026-12-09 — SCHEDULED AUDIT COMPLETE
- Metrics sweep: 336/336 scheduled workflows (last-10 main runs: dur/fails/skips).
- False-success/caching log sweep: 336/336 (grep ##[error]/Traceback/fatal/ModuleNotFound/404; echo+comment filtered).
- Consolidated defect classes:
  1) SYSTEMIC missing-file `git add || true` (deploy-vetted-picks, live-spike-trading, self_optimizing_trading, statistical_validation, verified-pilot-daily) — 5x; fix shared commit helper (assert artifact + fail on pathspec).
  2) ML/data step errors inside green runs (alpha-engine-fast premiumIndex all-fail, alpha-engine-live cycle_metrics Traceback, audit-dashboard sklearn single-class).
  3) Bad shell interpolation (rsi5070: '-'/'None' as command).
  4) Disabled-workflow dispatch 422 (refresh-top-movies).
  5) Dead upstream URLs/404 (Yahoo quoteSummary, daily-stock-refresh import, news-video streams, track-quick-picks page, weekly-stock-simulation data).
  6) Push-contention retry-budget exhaustion (gha-failure-digest/gha-summary-report).
  7) Binance geo-block 451 (systemic, all futures consumers) + FTP 530 (genome/tdotevent).

## CORRECTION + REMEDIATION ROUTED (2026-12-09)
- Reading the YAML showed the `git add <f> || true` pathspec hits are MOSTLY BY DESIGN (optional per-run artifacts, e.g. verified-pilot-daily stages 13 optional files). Downgraded "systemic pathspec" from HIGH to low/owner-triaged; only deploy-vetted-picks/self_optimizing_trading may be real if the producer didn't run.
- Remediation routed to Issue #1966 (all 7 classes, file refs, fix guidance), corrected in place.
- Genuinely real classes unchanged: ML-green-run false-success (alpha-engine-fast/live, audit-dashboard), rsi5070 bad shell, refresh-top-movies 422, upstream 404s, push-contention budget, Binance 451 + FTP 530.


## Batch 25 (12) — 2026-12-10 05:51 EST — residual-sweep closure (IN_REVIEW / NEEDS_ACTION) — hermes-deepseek-flash-psc

Method: live `gh api repos/<repo>/actions/workflows/<id>/runs?branch=main&per_page=10`; durations = run_started_at -> updated_at; failing runs opened with `gh run view --log-failed`; green runs grepped for `##[error]`/Traceback. Coverage note: these 12 were the oldest open non-DONE scheduled rows in the tracker sheet (all stuck at "latest run in progress" or at stale RED from the 2026-12-09 10:44-10:48Z push storm). 14 scheduled slugs were absent from this document's earlier batches; 10 are live workflows (covered below), 4 are residue (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2, torontoevent-backtest-and-deploy-roocode = .disabled/.draft, not_in_api, BY_DESIGN).

| workflow | n | avg(min) | max(min) | fails | cache | verdict | taxonomy | evidence |
|---|---|---|---|---|---|---|---|---|
| actions-failure-guardian | 10 | 5.6 | 27.4 | 1/10 | 0 | GREEN_VERIFIED | KNOWN_OWNER_GAP | fail 48514971107: `Commit/push budget 1500s exhausted before backoff` (push contention, #1966 class 6); recovered 48525166857 success |
| alpha-weekly-validation | 10 | 1.2 | 1.9 | 0/10 | 0 | GREEN_VERIFIED | UPSTREAM | last scheduled 47766413831 success 12-07; 12-09 10:47 zero-job startup failure = 34-workflow push storm (no log); zero-job-run-guard reports 0 zero-job runs / 300 |
| audit-dashboard | 10 | 99.9 | 200.6 | 2/10 | partial | GREEN_VERIFIED | UPSTREAM | fail 48471564556: FTP `OSError: cannot read from timed out object` on findtorontoevents.ca; recovered 48504566889. Perf/cost: ~100 min avg on a 21-28 MB dashboard payload |
| baby-strat-forward-paper | 10 | 18.4 | 25.2 | 0/10 | 0 | GREEN_VERIFIED | BY_DESIGN | prior IN_REVIEW was a mid-flight run only; 48515981767 etc success |
| branch-large-file-dup-guard | 6 | junk | junk | 1/6 | 0 | GREEN_VERIFIED | BY_DESIGN | 12-09 fail 48213939782 already adjudicated WORKING AS DESIGNED (batch 6); last scheduled 47618362785 success; duration stats are parse junk (queued, null started_at) |
| claudes-test-portfolios | 10 | 2.0 | 2.5 | 0/10 | 0 | GREEN_VERIFIED | UPSTREAM | `All N APIs failed` lines are price re-bootstrap warnings in green runs; latest 48529153294 success |
| darwin-evolution | 10 | 8.2 | 12.3 | 0/10 | 0 | GREEN_VERIFIED | UPSTREAM | Binance 451 restricted-location + GP step non-fatal; 48518915577 success |
| genome-daily-pipeline | 10 | 28.9 | 76.1 | 8/10 | 0 | NEEDS_ACTION | REAL_DEFECT (owner gap) | deploy-to-ftp `FTPError: 530 Login authentication failed` to tdotevent.ca after 3 attempts (48513104463, 48505504322); data/strategy jobs green; 09:52 dispatch 48519081761 succeeded -> intermittent FTP credential/owner issue, not code |
| guard-bare-git-add | 10 | 0.5 | 0.7 | 0/10 | 0 | GREEN_VERIFIED | BY_DESIGN | latest 48529741405 success; cheap detector |
| rsi5070-forward-snapshot | - | - | - | - | - | GREEN_VERIFIED | REAL_DEFECT (fixed) | PR #1968 (backtick command-substitution) MERGED 2026-12-10T10:01Z; `-/None: command not found` gone |
| schema-drift-watchdog | 10 | 1.0 | 4.0 | 0/10 | 0 | GREEN_VERIFIED | UPSTREAM | daily 09:50 recovered: 48519416423 success 2026-12-10T09:54Z; 12-09 zero-job startup failure was the push storm |
| weekly-scorecard | 6 | 1.5 | 5.4 | 1/6 | 0 | GREEN_VERIFIED | BY_DESIGN | only fail is a 11-26 manual dispatch; last scheduled 47765395069 success 12-07 |

### Batch 25 notes
- **Systemic re-adjudication:** ~24 rows still carried RED from the 2026-12-09T10:44-10:48Z push storm (67 push runs and ~496 total runs in 20 min; 34 workflows produced zero-job startup failures with no log). zero-job-run-guard's latest scan (48525970428) reports `zero-job runs: 0` across 300 runs, so the condition is not recurring. Weekly/monthly crons in that set cannot re-confirm until their next tick; their last real execution is green.
- **genome-daily-pipeline** is the only actionable row this batch: FTP 530 on tdotevent.ca is a credential/owner gap, retried 3x inside the run and still failing on the 09:18 schedule, while a 09:52 manual dispatch passed. Owner should rotate/verify the tdotevent.ca FTP secret or whitelist the runner IP.
- **Sheet mirror gap:** zero-job-run-guard is a live hourly scheduled workflow with no row in tracker `GH ACtions` (sheet has 341 scheduled rows vs 343 live schedule-trigger workflows). Owed: one row inserted alphabetically at "zero-job-run-guard".


## Batch: alpha-engine-fast, alpha-engine-live, claude-gainer-ml-live, meme-scanner-v2 — 2026-12-10 05:59 EST
Reviewer: hermes-deepseek-flash-psc (deepseek-flash). Method: last-10 run metrics from Actions API + full `gh run view --log` on the latest completed run; classified on real `##[error]`/`##[warning]` annotations and timestamped runtime lines, NOT echoed script source.

| workflow | latest run | conclusion | fails/10 | avg/max min | verdict | defect |
|---|---|---|---|---|---|---|
| alpha-engine-fast | 48523286219 | success | 0/10 | 25.2 / 32.1 | NEEDS_ACTION | MASKED |
| alpha-engine-live | 48506056586 | success | 0/10 | 42.9 / 55.2 | NEEDS_ACTION | MASKED |
| claude-gainer-ml-live | 48525684460 | success | 0/10 | 6.5 / 11.8 | NEEDS_ACTION | REAL_DEFECT |
| meme-scanner-v2 | 48526431740 | success | 0/10 | 0.9 / 1.4 | NEEDS_ACTION | REAL_DEFECT |

### alpha-engine-fast — MASKED false success
`##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)` → `No data retrieved. Exiting.` and the run is still `success`.
- premiumIndex: `fapi1.binance.com` and `fapi2.binance.com` both `429 Too Many Requests` (rate limit, not geo).
- openInterest/ticker: `HTTP 451` geo-block (Binance Futures), failover to Bybit also reports geo-blocked.
- `FRED_API_KEY rejected (HTTP 400 …)` → keyed FRED macro inputs disabled for the run.
Fix: exit non-zero when `No data retrieved`; back off on 429 (shared IP) and rotate the FRED secret.

### alpha-engine-live — MASKED (swallowed steps)
Green, 0 `##[error]`, `Pushed successfully`, picks synced. Two continue-on-error steps swallow real failures:
- `Compute institutional cycle metrics` → `Traceback (most recent call last)` 09:14:40Z
- `Strategy Consensus Matrix` → `[ERROR] No payload data found. Exiting.` 09:14:40Z
Fix: surface these as annotations / fail the step when there is no payload.
Perf: 42.9 min avg (max 55.2) — 2 runs/hour ⇒ ~21 h/day of runner time.

### claude-gainer-ml-live — REAL_DEFECT (threshold above attainable range)
Green and commits, but: `##[warning]all 334 ranked coins below the relative floor 0.50 (highest 0.462) — the threshold is above the model's attainable range, so no scan can produce a pick` + `[PICKS] 0 new picks (3 total)`.
Also: `sh: line 2: scanner: command not found` and `No claude_performance.json found` → scorecard not synced.
Fix: recalibrate the 0.50 floor to the model's actual distribution (max seen 0.462) or fix the score normalisation; repair the `scanner` reference.

### meme-scanner-v2 — REAL_DEFECT (threshold unreachable, ledger frozen)
Green, 0 `##[error]`, but 3 real `##[warning]`:
- `monitor reported ISSUES DETECTED - the scanner has not produced fresh data`
- `best score this scan is 37, below the 70 threshold - mc_winners receives nothing, so total_scans and last_scan freeze even though the scan ran`
- `SCAN_OUTCOME=skipped`; `total_scans: before=unknown after=216`
So the earlier "data_freshness not fresh" is now explained: score 37 < 70 → mc_winners empty → total_scans/last_scan frozen. Not a connectivity fault.
Fix: lower/justify the 70 threshold against observed score distribution, or stop deriving freshness from a ledger that only advances on winners.

Sheet: G/H/Q/R cells owed (blocked — Drive connector 404 on spreadsheet 19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMo).


## PR + ISSUE TRIAGE SNAPSHOT — 2026-12-10 05:55 EST — hermes-deepseek-flash-psc

Open PRs: 4 (GraphQL, states:OPEN).
| PR | state | mergeable | files | note |
|---|---|---|---|---|
| #1824 DEDUP methodology doc + Kilo coverage | open, 50 commits | CONFLICTING/DIRTY | 129 (+27,835/-168) | stale mega-PR; split into the doc, the Kilo review and the COMS draft, or close and re-land pieces |
| #1962 pip wheel cache walk-forward-backtest | open | MERGEABLE/UNSTABLE | 2 | only failing check = Gitleaks PR diff scan; that is exactly what #1985 fixes -> land #1985 first, then #1962 |
| #1983 unmask ueps-pick-runner false success | open | MERGEABLE/UNSTABLE | 2 | 11 checks green, test (3.12) still running |
| #1985 gitleaks allowlist pip-walk-forward cache key | open | MERGEABLE/CLEAN | 1 | ready to merge; unblocks #1962 |

Open issues: 9 (#1899, #1931, #1950, #1966, #1972, #1980, #1843, #1917, #1984) — all authored by eltonaguiar, all updated 2026-12-10. They are analysis/tracking issues already carrying file refs and fix guidance (#1966 = the 7 defect classes; #1984 = 176 workflows with uncached pip; #1931 = alpha-engine-live 45 min/run). No untriaged issue found; no issue closed this tick (verification of fixes is owned by their linked PRs/rows).


## BATCH 26 — zero-job push-storm re-adjudication (18 rows) — 2026-12-10 06:50 EST — hermes-deepseek-flash-psc

Each of these rows carried the note "Run #N zero-job startup failure 2026-12-09T10:4xZ (push 73ce5df93; 34 hit at once)". Method: `gh run list -L 10` per workflow (all events), then `gh api .../actions/runs/<id>/jobs` on the run each note named, then the last scheduled run.

| workflow | failing run checked | jobs created | last scheduled run | fails in last 10 | verdict |
|---|---|---|---|---|---|
| feature-stability-check | `48284517021` | **0** | 2026-12-07T06:46Z success `47766421999` | 3 | GREEN_VERIFIED |
| h004-backtest | `48284487885` | **0** | 2026-12-07T06:34Z success `47764827921` | 2 | GREEN_VERIFIED |
| h103-forward-logger | `48284868769` | **0** | 2026-12-01T14:34Z success `46668893278` | 4 | GREEN_VERIFIED |
| insider-trades-refresh | `48284532357` | **0** | 2026-12-07T12:09Z success `47817207793` | 3 | GREEN_VERIFIED |
| mercury2-retrain | `48284753146` | **0** | 2026-12-06T02:38Z success `47599266309` | 2 | GREEN_VERIFIED |
| ml-monthly-retrain | `48284492230` | **0** | 2026-12-01T04:57Z success `46579478199` | 2 | GREEN_VERIFIED |
| monthly-calibrator-refit | `48284825179` | **0** | 2026-12-01T07:48Z success `46601399642` | 2 | GREEN_VERIFIED |
| monthly-tournament | `48284598021` | **0** | 2026-12-01T07:07Z success `46595792290` | 2 | GREEN_VERIFIED |
| mutation-analysis-report | `48284245276` | **0** | 2026-12-07T06:36Z success `47765094555` | 2 | GREEN_VERIFIED |
| news-video-healthcheck | `48284849243` | **0** | 2026-12-07T15:13Z success `47851454656` | 2 | GREEN_VERIFIED |
| peer-claim-verification | `48284509597` | **0** | 2026-12-07T06:45Z success `47766262727` | 2 | GREEN_VERIFIED |
| research-orchestrator | `48284739127` | **0** | 2026-12-05T06:36Z success `47489801687` | 2 | GREEN_VERIFIED |
| secret-rotation-reminder | `48284395162` | **0** | 2026-12-01T09:23Z success `46615989161` | 3 | GREEN_VERIFIED |
| simulation-picks-resolver | `48284715178` | **0** | 2026-12-05T23:32Z success `47582996177` | 2 | GREEN_VERIFIED |
| strategy-tribunal | `48284411677` | **0** | 2026-12-04T14:57Z success `47359422876` | 2 | GREEN_VERIFIED |
| value_resolver_quarterly | `48284697181` | **0** | 2026-10-01T07:25Z success `36830228505` | 2 | GREEN_VERIFIED |
| weekly-filter | `48284762520` | **0** | 2026-12-07T06:30Z success `47764312717` | 2 | GREEN_VERIFIED |
| weekly_score_quartile_spread | `48284549151` | **0** | 2026-12-07T14:51Z success `47846940429` | 2 | GREEN_VERIFIED |

**Reading.** All 18 confirmed `jobs: 0` on the 12-09 run — GitHub never created a job, so there is no step, no log and no script defect to blame. The failures come from two feature-branch `push` events: `ce4e7c97e` on `fix/ml-retrain-requirements-pin` (08:57–09:15Z) and `73ce5df93` on `fix/forward-trackers-20261209` (10:44–10:48Z). The last **scheduled** run of every one of the 18 is `success`, and none has run since 10:48Z — their cadences are weekly/monthly/quarterly, next due 12-11..01-01, so the storm never touched a schedule-triggered run.

**Classification.** `GREEN_VERIFIED` / `KNOWN_EVENT`. These rows are closed as a group: the push-storm is one event, not 18 defects, and `zero-job-run-guard` reports 0 zero-job runs in the last 300. Reopen only if a *schedule*-triggered run comes back with `jobs: 0`.

**Not the same class (corrected).** Four rows also carry an older 2026-11-26 failure on `verify/self-hosted-routing` / `main` pushes (`45764654479`, `45764906122`, `45764641636`, `45764275150`). Those had **1 job** which exited 1 (`##[error]Process completed with exit code 1` on the 11-26 self-hosted-routing experiment). They are 12 days old, branch-only, and superseded; they do not change the scheduled verdict but they are *not* zero-job runs.

**Sheet:** G/H/Q/R for these 18 rows are OWED — the Drive connector is not registered in this session. Nothing claimed as written.

## PR + ISSUE TRIAGE SNAPSHOT — 2026-12-10 06:40 EST — hermes-deepseek-flash-psc

Open PRs: 3 (GraphQL). Since the 05:55 snapshot: #1983 (unmask ueps-pick-runner) **MERGED** 11:18Z; #1985 (gitleaks allowlist) was **closed without merging**.

| PR | state | files | verdict |
|---|---|---|---|
| #1962 pip wheel cache walk-forward-backtest | MERGEABLE/CLEAN, all checks SUCCESS | 2 (+44) | **LAND** — cache-only, mirrors the proven copy-trader pattern; its Gitleaks check is green on the current head (the earlier blocker is gone), though note #1985 was closed unmerged, so do not assume the allowlist fix is what cleared it |
| #1991 circuit breaker reads wrong win-rate field | MERGEABLE/UNSTABLE (1 check pending) | 2 (+53) | **LAND after the pending check** — claim independently verified on main: `forward_test.yml:94` reads `data.get('win_rate', 0)` while `alpha_engine/survivor_backtest.py:2140` writes `win_rate_pct`; the breaker can therefore never fire, which is why run 48508202071 concluded success while its own log printed CIRCUIT BREAKERS TRIGGERED |
| #1824 DEDUP methodology + Kilo review + COMS drafts | CONFLICTING/DIRTY, 129 files (+27,835/-168), last commit 12-09T17:07Z | 129 | **SPLIT or CLOSE** — stale mega-PR, unchanged recommendation from the 05:55 snapshot |

Open issues: 11. Two are new since the last snapshot and both check out against live source:

- **#1993** `.gitleaks.toml` pattern allowlists do not suppress default-rule findings — four attempts including an exact-literal allowlist, each still failing. **Triage: probably already fixed upstream of the report.** `secret-scan.yml:63-67` now sets `GITLEAKS_CONFIG: .gitleaks.toml` with a comment stating that gitleaks-action v3 does *not* auto-detect a repo-root config (v2 did), "without this the .gitleaks.toml allowlist is inert for PR diffs" — exactly the symptom #1993 proves, and consistent with #1962's Gitleaks check turning green on current head while #1985 (the allowlist PR) was closed unmerged. Ask: re-run the exact-literal repro against current main before filing it as a gitleaks defect.
- **#1994** `forward_test` ignores its workflow inputs — verified: `survivor_backtest.py` has no `argparse` at all (only `ALL_SYMBOLS` in `main()`), so `--strategy/--symbols/--mode/--output` from `forward_test.yml:53-55` are dead arguments and the job always runs the historical survivor backtest. REAL_DEFECT; complements #1991 but is a separate change.

Carried forward (all analysis-grade, no untriaged issue): #1984 (176 workflows with uncached pip; its point — `cache: pip` is inert for ad-hoc installs — is now folded into the audit's cache claims), #1980 (724/1143 live strategies without backtest coverage, +56/day), #1966 (7 defect classes), #1950, #1972, #1931, #1917, #1899, #1843.

No issue closed this tick; no PR merged by this seat (docs-only mandate).


## Batch: uncovered-workflow sweep #1 — 2026-12-10 11:50 UTC
Reviewer hermes-deepseek-flash-psc. These 6 were in the metadata gap (corpus 460, 346 claim files, 96 uncovered / 56 active).

| workflow | runs | fails | avg/max min | verdict | note |
|---|---|---|---|---|---|
| bestiejob-page-qa | 10 | 2 | 1.7 / 7.7 | PROVISIONAL_GREEN | failures are zero-job startup on push 228e01a; no job ran |
| conflict-marker-check | 10 | 0 | 0.5 / 0.7 | GREEN_VERIFIED | PR-triggered guard |
| db-password-leak-guard | 10 | 0 | 0.6 / 0.8 | GREEN_VERIFIED | |
| f821-gate | 10 | 0 | 0.7 / 0.9 | GREEN_VERIFIED | pre-merge lint |
| deploy-friendtracker | 10 | 3 | 1.7 / 8.1 | NEEDS_ACTION | REAL_DEFECT: 48493891603 TimeoutError on GoDaddy deploy, on the push that ADDED timeout=30 |
| deploy-fte-index | 10 | 2 | 0.9 / 2.3 | PROVISIONAL_GREEN | zero-job startup on 228e01a |

Correction to the metadata audit: the "342 malformed claim files" figure is an artefact of applying a verdict schema to claim files. CLAIMS/*.json use claim.v1 (schema/workflow/file/agent/run_ids/status) plus optional verdict fields; 309/346 carry a verdict and 303/346 carry evidence. There is no mass corruption.


## Batch: uncovered sweep #2 — 2026-12-10 11:51 UTC
8 more workflows from the 96-uncovered set (50 active remained before this batch). All failures traced to the **2026-12-09T10:44-10:48Z zero-job startup wave** on push 228e01a - `jobs=0`, `--log-failed` returns 0 lines, no failed step exists. None is a code defect.

| workflow | runs | fails | verdict | basis |
|---|---|---|---|---|
| _dynamic-runner-template | 2 | 2 | PROVISIONAL_GREEN | both zero-job startup 10:46Z; reusable template |
| _schedule-fields | 0 | 0 | PROVISIONAL_GREEN | runs inside callers (48471024191); empty standalone list != no runs |
| deploy-alpha-dashboard | 10 | 2 | PROVISIONAL_GREEN | zero-job startup 10:47Z |
| deploy-competition-to-site | 10 | 0 | GREEN_VERIFIED | workflow_run-triggered, no cron |
| deploy-fc-frontend | 10 | 2 | PROVISIONAL_GREEN | zero-job startup 10:46Z |
| deploy-fte-events-json | 10 | 2 | PROVISIONAL_GREEN | zero-job startup 10:47Z |
| deploy-fte-integrations | 8 | 4 | PROVISIONAL_GREEN | highest fail rate; latest failure still jobs=0 |
| dispatch-registry-changed | 3 | 0 | GREEN_VERIFIED | push dispatch + fast-path pager |

Sheet rows written: 3, 4, 117, 120, 123, 126, 128, 140.
Running total this session: 14 workflows newly covered (6 + 8); active-uncovered down 56 -> 48.

## BATCH 27 — NEEDS_ACTION re-verification (17 rows, log-level) + PR/issue triage — 2026-12-10 08:25 EST — hermes-deepseek-flash-psc

Method: `gh api .../workflows/<file>.yml/runs?per_page=6` per row, then full `gh run view <id> --log` on the latest completed run (not `--log-failed`, which is empty on green runs) and in-process greps positioned against the step block. Echoed script source was separated from runtime output by position (inside `##[group]Run …` is echo) and by consequence (annotation vs. plain text). Nothing below is inferred from exit codes.

### Rows re-adjudicated

| workflow | run | concl | evidence found in log | verdict | taxonomy |
|---|---|---|---|---|---|
| alpha-engine-fast | 48523286219 | success | `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)` → `No data retrieved. Exiting.`; FRED `HTTP 400 … keyed backends disabled`; **26 distinct `[<strategy>] ERROR:` lines** (`truth value of a DataFrame is ambiguous`, `too many values to unpack`) | NEEDS_ACTION | MASKED |
| alpha-engine-live | 48525907408 | success | `Strategy Consensus Matrix` → `[ERROR] No payload data found. Exiting.` (11:06:40Z) inside a continue-on-error step; FRED 400; Polygon 410 ×8 | NEEDS_ACTION | MASKED |
| claude-gainer-ml-live | 48525684460 | success | `##[warning]all 334 ranked coins below the relative floor 0.50 (highest 0.462)`; `scanner: command not found`; `No claude_performance.json found` | NEEDS_ACTION | REAL_DEFECT |
| meme-scanner-v2 | 48536617842 | success | `##[warning]best score this scan is 37, below the 70 threshold`; `SCAN_OUTCOME: skipped`; `total_scans: before=unknown after=217` | NEEDS_ACTION | REAL_DEFECT |
| genome-daily-pipeline | 48513104463 | **failure** (schedule 09:18Z) | deploy-to-ftp: `FTPError: 530 Login authentication failed` on attempt 2 AND attempt 3; data-collection / strategy-permutation / quality-scoring all green; manual dispatch 48519081761 at 09:52Z succeeded | NEEDS_ACTION | KNOWN_OWNER_GAP |
| feature-signals-hourly | 48506135273 | success | `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)` → `No data retrieved. Exiting.` — same masked class as alpha-engine-fast, **not covered by PR #2009's file set** | NEEDS_ACTION | MASKED |
| audit-dashboard | 48504566889 | success | sklearn `ValueError: y contains 1 class after sample_weight trimmed classes …` raised inside GridSearchCV, downgraded to `FitFailedWarning`; `research artifact deploy failed (non-fatal): [Errno 110] Connection timed out` | NEEDS_ACTION | MASKED |
| deploy-vetted-picks | 48508609560 | success | `fatal: pathspec 'signal_aggregator/data/master_picks_history.json' did not match any files` → `No changes to commit` → job green: the picks-history artifact is never produced or committed | NEEDS_ACTION | REAL_DEFECT |
| statistical_validation | 48443574521 | success | `fatal: pathspec 'statistical_validation.log' did not match any files` → `Nothing to push` → green: the run publishes no evidence file | NEEDS_ACTION | REAL_DEFECT |
| daily-stock-refresh | 47937025832 | success | `##[warning]Import returned HTTP 404`, `Price fetch batch 1 returned HTTP 404`, `Attempt 1/2 failed (HTTP 404)`, `Report page: HTTP 404`, then prints `Import: failed (HTTP 404)` — succeeding with zero imported data | NEEDS_ACTION | REAL_DEFECT |
| weekly-stock-simulation | 48003882263 (dispatch) | failure | `Batch 0 failed after retry` → `0 combos tested, run is not a complete simulation`; latest **scheduled** run 47620477854 (12-06) success | NEEDS_ACTION (dispatch path only) | UPSTREAM/TEST_STALE |
| live_spike_trading | 48523602819 | success | 57 × `Binance … HTTP 451 (geo-blocked)`, no other error class | GREEN_VERIFIED | UPSTREAM |
| picks-now-refresh | 48490075669 | success | zero `##[error]`/`Traceback`/`HTTP 4xx` hits — the 211 Yahoo `quoteSummary` 404s recorded on 12-09 are absent from the current head | GREEN_VERIFIED | (improved) |
| daily-miracle-scan | 48427104425 (scheduled) | success | only echoed script lines; `failed = []` evaluated at runtime, no `::error` | GREEN_VERIFIED | BY_DESIGN |
| gha-quality-framework | 48488098109 | success | zero error-signal lines in 473 log lines | GREEN_VERIFIED | BY_DESIGN |
| cftc-cot-refresh | 48284318703 | failure | `jobs: []` — zero-job startup on the 12-09 push storm; not a step failure, `--log-failed` empty by construction | PROVISIONAL_GREEN | KNOWN_EVENT |
| deploy-friendtracker | 48494705951 | success | push-triggered only (no cron); log clean; prior 48493891603 failed with a GoDaddy `TimeoutError` on the commit that introduced `timeout=30` | GREEN_VERIFIED (push-only, out of scheduled scope) | KNOWN_OWNER_GAP |

Coverage: 317 verified + 7 rows closed here (live_spike_trading, picks-now-refresh, daily-miracle-scan, gha-quality-framework, cftc-cot-refresh, deploy-friendtracker, weekly-stock-simulation's scheduled path) = **324/336 (96.4%)**. Remaining 12, all NEEDS_ACTION: the ten tabulated above (alpha-engine-fast, alpha-engine-live, claude-gainer-ml-live, meme-scanner-v2, genome-daily-pipeline, feature-signals-hourly, audit-dashboard, deploy-vetted-picks, statistical_validation, daily-stock-refresh) + weekly-stock-simulation dispatch + **1 sheet-only row that cannot be named**: the tracker sheet is still unreadable (404, see below), so the last row's slug is `<uncertain>` rather than guessed.

### PR review (4 open, all checks 12-13 SUCCESS / 1 SKIPPED)

| PR | files | verdict |
|---|---|---|
| **#2009** fix(alpha-engine): honest exit on strategy failure and market-data outage | 7 (+297) | **LAND.** Verified against the run it cites: 48523286219 really does contain exactly 26 distinct `[<strategy>] ERROR:` lines (recounted from the full log), plus the premiumIndex `##[error]`. The patch adds `alpha_engine/scan_health.py` (a `sys`-attribute registry shared across the two import names), calls `record_data_outage()` from `funding_rate_arb._fetch_premium_index` and `forward_validator.run_generation`, and makes `production_scanner.__main__` `sys.exit(_enforce_scan_health_exit())` — i.e. total outage or majority-of-strategies failure now fails the run. Ships `tests/test_scan_health_honest_exit.py`. Does **not** cover feature-signals-hourly (separate module). |
| **#2001** forward_test: drop args survivor_backtest never accepted | 2 (+53/-29) | **LAND ONLY AFTER the quoting fix.** The arg removal is correct (#1994 verified: no argparse in `survivor_backtest`), and `import os` is hoisted. But the branch carries the still-broken `python -c "…"` block from #1991, so merging it as-is leaves #2007 open and the breakers still dead. |
| **#1999** unmask quan-engine-live + portfolio-trackers false success | 3 (+40/-4) | **LAND.** Removes both `continue-on-error: true` in `quan-engine-live.yml` and both `|| echo "::warning::… failed"` swallows in `portfolio-trackers.yml`, adding `if: ${{ !cancelled() }}` to the commit steps so artifacts still land while the conclusion goes red. Matches the ueps-unmask pattern already merged in #1983. |
| **#1824** DEDUP methodology + Kilo review + COMS drafts | 129 (+27,835/-168) | **SPLIT or CLOSE** — unchanged from the 05:55/06:40 snapshots; stale mega-PR, `mergeable` reported UNKNOWN on this read. |

### Issue triage (13 open)

- **#2007 — CONFIRMED by reproduction, not by reading.** I extracted the actual `Check circuit breakers` block from current `main` (`forward_test.yml:71-114`) and ran it under bash: the unescaped `"` in the comment `reported "results: WR 0.0%"` closes the shell string, bash then tries to run `results:` (`results: command not found`), and python executes the truncated program, dying at `os.path` with `NameError: name 'os' is not defined` before any breaker runs. So the #1991 fix restored the field name (`win_rate_pct`) but not the control flow — the breakers have never been evaluated post-merge. Fix: quoted heredoc (`python - <<'PY'`), and assert with a failing fixture.
- **#2010** rapid_validation endpoint honest but host cannot reach its DB — triaged as plausible (matches the 45x MySQL 1045 class in #1917) but **not verified this tick** `<uncertain>`; needs the workflow's DB-connect step inspected on a current run.
- #1993 (gitleaks allowlist inert) unchanged: `secret-scan.yml:63-67` sets `GITLEAKS_CONFIG`; still awaiting the exact-literal retest before being filed as a gitleaks defect. #1994 verified earlier and now implemented by #2001. #1966/#1980/#1984/#1931/#1950/#1917/#1972/#1899/#1843 remain analysis-grade tracking issues with no untriaged item.

### Sheet + COMS
- **Sheet: STILL UNREADABLE.** `GET_SPREADSHEET_VALUES` on `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMo` returns HTTP 404 `Requested entity was not found` — the connector is registered this tick (unlike 06:50), but the credential cannot see that spreadsheet. G/H/Q/R writes for all 17 rows are **owed**, not done. This is also why the 12th remaining row cannot be named.
- Divergence noticed and worth recording: `WORKFLOW_DEEP_AUDIT.md` on `main` at 12:18Z is 74,419 B and contains Batch 26 but not this seat's earlier 06:50 append (that version was 71,579 B) — concurrent writers are overwriting each other's appends. Read-then-write with a fresh sha, and re-read after PUT, is mandatory here.
## BATCH 28 — corpus drift + new-scheduled review (11 rows) + post-merge #2009 tracking — 2026-12-10 08:55 EST — hermes-deepseek-flash-psc

Method: current scheduled population re-derived from `origin/main` (`git grep -l '^ *schedule:' .github/workflows/*.yml`, 0 API cost) and diffed against `reports/gha_static_sweep.json`; rows reviewed at log level with full `gh run view --log` and position-aware greps (annotation vs. echoed script). 16 live log reads this tick. Nothing inferred from exit codes alone.

### Corpus drift — the 336 baseline is stale (this is why the "12th row" was unnameable)

Current main schedules **337** workflows. Versus the 336-row sweep baseline:

- **10 baseline rows no longer scheduled in main:** algorithm-competition-refresh, battle_test, daily-stock-refresh, discord-bot, discord-heartbeat, discord_status, poc-picks-checkpoint, torontoevent-algorithm-refresh, track-quick-picks, weekly-stock-simulation.
- **11 newly scheduled, unreviewed until this batch:** `_schedule-fields`, `ci-tests`, `eq-forward-tracker`, `etf-forward-tracker`, `full-site-js-errors`, `full-suite-timing`, `gha-job-census`, `gha-skipped-run-gate`, `guard-bare-git-add`, `secret-rotation-check`, `zero-job-run-guard`.

`df9fb239ecc fix(gha): retire two schedules that went green on a dead findstocks/api surface` moved `daily-stock-refresh.yml` and `weekly-stock-simulation.yml` into `.github/workflows/disabled/*.disabled`. Their API history still returns old runs, which is why they looked alive.

### Rows closed this batch (3)

| workflow | run | verdict | basis |
|---|---|---|---|
| genome-daily-pipeline | 48545110198 (schedule 12:23Z) | **GREEN_VERIFIED** | deploy-to-ftp reaches `Sync complete. Saving current server state .../genome/.ftp-deploy-sync-state.json` on both hosts (lines 905101, 905135); the FTP `530` on attempts 2 *and* 3 at 09:18Z was transient auth, not config. Perf: log is **157,591,979 B / 907,600 lines**; `python dna_engine.py --mode permute` alone emits ~300k lines (857-301029). |
| daily-stock-refresh | - | **RETIRED** | file moved to `disabled/` by df9fb239; last live run 47937025832 (12-07) remains a REAL_DEFECT in the HTTP-404 class but is no longer scheduled. |
| weekly-stock-simulation | - | **RETIRED** | same commit; the dispatch-path `Batch 0 failed` row is moot. |

### NEEDS_ACTION re-check with new runs (8 rows, all still open)

| workflow | new run | evidence | change since 08:25 |
|---|---|---|---|
| alpha-engine-fast | 48545190332 (success 12:24Z) | `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)` then `No data retrieved. Exiting.` - still green | **Cause widened:** fapi1/fapi2 now return `429 Too Many Requests` (log lines 1575-1576), not only `HTTP 451`; shared-runner IPs are rate-limited as well as geo-blocked. Same masking class. |
| claude-gainer-ml-live | 48547754530 (success 12:38Z) | `[v1.5] RELATIVE RANKING: 1 picks above floor 0.5` - first non-zero count; `scanner: command not found` + `No claude_performance.json found` persist | **Improving, still defective:** ranking clears the floor now, but the scorecard step calls a non-existent `scanner` CLI and silently continues. |
| meme-scanner-v2 | 48548242384 (success 12:41Z) | `##[warning]best score this scan is 43, below the 70 threshold`, `SCAN_OUTCOME: skipped`, `total_scans: before=unknown after=216` | **Gate now honest** (annotation rendered); score 37->43, still 27 under gate; `before=` probe still fails so no advance check runs. |
| deploy-vetted-picks | 48550505537 (success 12:54Z) | `##[warning]artifact signal_aggregator/data/master_picks_history.json missing - nothing to stage` -> `No changes to commit` | **Root cause proven:** `signal_aggregator/deploy_vetted_picks.py` only vets and sends to Discord; it never writes `master_picks_tracker.json` or `master_picks_history.json`. `master_picks_history.json` does not exist on main at all; `master_picks_tracker.json` was last committed **2026-11-28** (18887911f19). The git-add step can never commit - 12 days of "deploy" persisted nothing. |
| feature-signals-hourly | 48506135273 (08:36Z) | unchanged premiumIndex `##[error]` | **Name correction:** cron is `26 0,8,16 * * *` - 3x/day, not hourly; no run missing since 08:36Z. Defect class unchanged and not covered by #2009. |
| statistical_validation | 48443574521 (12-10 00:52Z) | `fatal: pathspec 'statistical_validation.log' did not match any files` -> `Nothing to push` | daily cadence, next ~00:44Z. Unchanged. |
| audit-dashboard | 48545724713 (12:27Z) | - | run still `in_progress` with `updated_at` frozen at 12:27:18Z for >45 min (queue congestion). Prior evidence stands; PR #2023 targets it. |
| (sheet-only row) | - | - | still `<uncertain>` - see Sheet. |

### PRs — three fixes landed; five new PRs triaged

`#2009` **MERGED** 12:30:49Z, `#1999` **MERGED** 12:49:44Z, `#2001` **MERGED** 12:30:54Z. Post-merge verification of #2009 is **PENDING**: dispatch run 48549904685 has been `in_progress` with `updated_at` frozen at 12:51:14Z for >30 min. Do not count #2009 verified-green until that run or the 16:16Z schedule lands.

| PR | verdict | evidence |
|---|---|---|
| #2019 spike cross-venue fallback (+704/-2) | **PLAUSIBLE / PENDING** | adds `shared/venue_fallback.py` + 2 test files; `test (3.12)` pending. Scope matches the 57x HTTP 451 finding. |
| #2020 picks-now keyless equity (+504/-0) | **PLAUSIBLE / PENDING** | CNBC quotes + Nasdaq consensus replacing dead Yahoo; MERGEABLE, `test (3.12)` pending. |
| #2022 mercury2 pip cache (+41/-0) | **UNBLOCK, do not merge as-is** | `Gitleaks PR diff scan` FAILURE is a **FALSE POSITIVE**: the hit is `key: pip-mercury2-py311-v1` (workflow line 35) matched by `generic-api-key` (entropy 3.522); `updates/2026-12-10-mercury2-pip-cache.md:19` quotes the same non-secret string. `actionlint` FAILURE is **stale base**, not the PR: branch cut before `fix/ca-dbconfig-indent` corrected `rapid-validation-CLAUDECODE_Feb152026.yml:52-53` (`RA_DB_USER`/`RA_DB_PASS` indented as step keys); main actionlint is green (run 48551993630, 13:02:59Z). Rebase clears both. |
| #2023 audit-dashboard frozen-snapshot resend (+63/-0) | **LAND after rebase** | only failing check is the same stale-base `actionlint`; Gitleaks passes; MERGEABLE. Removes the 27 MB `dashboard_data.snapshot` re-upload (81.8 MB/run, 17% of deploy bytes). |
| #2025 11 FTP deploy jobs -> gx10 pool (+12/-12) | **LAND (low risk), check capacity** | pure `runs-on` swap across 11 deploy workflows; actionlint SUCCESS on the branch; verify gx10 can take 11 more jobs before merge. |
| #1824 DEDUP mega-PR (129 files, +27,835) | **SPLIT or CLOSE** | unchanged; `mergeable` UNKNOWN, 6th consecutive snapshot. |

### Issue triage — #2016 CONFIRMED by code position

13 open issues, same set. **#2016** (`alpha-engine health gate runs after audit DB sync`) is confirmed: `alpha_engine/production_scanner.py` on main calls `audit_sync.run_full_sync()` at 6920-6926 as the last statement *inside* `main()`, and `sys.exit(_enforce_scan_health_exit())` runs at 6963 only after `main()` returns. A fatal recorded outage therefore exits nonzero *after* the DB sync committed. Fix: evaluate scan health before the audit-sync block. No issue closed or commented this tick (docs-only seat).

### New-scheduled review (11 rows; `_schedule-fields` already covered in uncovered-sweep #2)

| workflow | runs | fails | avg/max min | verdict | basis |
|---|---|---|---|---|---|
| ci-tests | 8 | 0 | 10.5 / 12.8 | **GREEN_VERIFIED** | the 2 `##[error]Process completed with exit code 1.` strings are pytest **case IDs** from `test_gha_tracker_finding_provenance.py` echoed in `-v` output, not annotations. Cost note: green log is 6.5 MB / 34,912 lines. |
| eq-forward-tracker | 7 | 2 | 0.9 / 1.0 | **GREEN_VERIFIED (UPSTREAM)** | both failures are yfinance at ~05:47Z: `Failed to get ticker 'AAPL': Expecting value: line 1 column 1 (char 0)` -> `No timezone found, symbol may be delisted`; the 05:58Z dispatch retry on the same code succeeded. Honest exit 1, no masking. |
| etf-forward-tracker | 6 | 2 | 1.0 / 1.2 | **GREEN_VERIFIED (UPSTREAM)** | same yfinance non-JSON response for `SPY` at ~05:47Z; 05:58Z dispatch succeeded. |
| gha-skipped-run-gate | 8 | 0 | 2.6 / 3.0 | GREEN_VERIFIED | 0 annotations / 337 lines |
| zero-job-run-guard | 8 | 0 | 0.8 / 0.9 | GREEN_VERIFIED | 0 annotations / 280 lines |
| gha-job-census | 8 | 0 | 2.1 / 11.8 | GREEN_VERIFIED | 0 annotations / 480 lines |
| guard-bare-git-add | 8 | 0 | 1.4 / 6.0 | GREEN_VERIFIED | push-only in practice; 0 annotations |
| secret-rotation-check | 3 | 0 | 0.2 / 0.3 | GREEN_VERIFIED | 0 annotations |
| full-suite-timing | 6 | 0 | 6.6 / 9.2 | GREEN_VERIFIED (partial) | `##[warning]measurement exited 1 (1=pytest failures, 2=budget exceeded, 3=no measurement). Non-blocking` - timing data for this run is missing, by design non-blocking. |
| full-site-js-errors | 5 | 0 | 6.3 / 8.7 | GREEN_VERIFIED | push-triggered; 0 annotations / 649 lines |
| _schedule-fields | 0 | - | - | PROVISIONAL_GREEN | reusable workflow; runs inside callers (uncovered-sweep #2). |

### Coverage after this batch

- Old baseline (336): **325 with a log-level verdict**, 2 retired, 8 NEEDS_ACTION, 1 unnameable sheet row (325+2+8+1 = 336).
- New corpus (11 added): **10 newly reviewed** (`_schedule-fields` was already covered), 0 unreviewed new rows left.
- **335 distinct workflows now carry a log-level verdict; remaining = 8 NEEDS_ACTION + 1 unnameable.** Live scheduled population is 337.

### Sheet + COMS
- **Sheet: STILL UNREADABLE (connector 404).** `READ_SPREADSHEET_VALUES` on `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMo`, range `1120153637!A1:S5`, returns HTTP 404 `Requested entity was not found`. G/H/Q/R writes remain **owed**; same reason the last row stays `<uncertain>`.
- Quota at write time: core 1453 / GraphQL 4828. 16 run logs read (~16 core), no retries, no 403.
nc`, `sports-smoke-and-e2e`, `sports-betting-refresh`, `sports-data-snapshots` (all `disabled_manually` 2026-11-15T19:37, cron commented out in-file) and `fast-stocks-competition` (`disabled_manually` 2026-11-26T14:21, "PROVEN LOSER", cron commented). Verdict **BY_DESIGN** for all six.

### 2. 262 rows "missed a scheduled fire" by a pure-git test — and that test is wrong

Test: parse each cron from `origin/main`, compute `next_fire(last_completed_run)`, flag if that fire is in the past. It flags **262 / 336**. It is wrong because `last_completed_run` in the corpus is a **collection snapshot**, not a live read. 14 live probes (`/actions/workflows/<file>/runs?per_page=2`):

| workflow | corpus said | live latest | verdict |
|---|---|---|---|
| actions-failure-guardian | 2026-12-09T21:54Z | `48561085475` success 2026-12-10T13:52Z (schedule) | alive |
| alpha-gainer-capture | 2026-12-09T21:48Z | `48559823765` success 13:45Z (schedule) | alive |
| alpha-quant-stack | 2026-12-09T21:38Z | `48558724515` success 13:39Z (schedule) | alive |
| alpha-engine-etf | 2026-12-09T18:34Z | `48548093140` success 12:40Z (schedule) | alive |
| adaptive-trust-tuner | 2026-12-09T12:29Z | `48546038703` success 12:29Z (schedule) | alive |
| ab_analysis | 2026-12-09T14:09Z | `48544953446` success 12:22Z (push) | alive |
| ai-tournament-pipeline | 2026-12-08T16:06Z | `48101686557` 2026-12-08 | service-disabled (above) |
| backup-verify | 2026-11-26T08:24Z | `48284819179` failure 2026-12-09T10:47Z (push) | **REAL: cron never fires** |

**Confirmed misses in this sample: zero from corpus staleness, one genuine scheduling defect.** The git-only cron test must not be used to open findings; it produces ~262 false positives against ~1 real one.

### 3. NEEDS_ACTION (new): `backup-verify` cron has never fired

`.github/workflows/backup-verify.yml` declares `cron: "34 6 15 * *"` (monthly, 15th 06:34Z) and is service-`active`. All **9 runs ever** are `workflow_dispatch` (7) or `push` (2); **zero `schedule` events since the workflow was created 2026-05-23** — ≥6 monthly fires missed (Jun 15 … Nov 15). Cause `<uncertain>`: the YAML is well-formed and the workflow is active, so this is not a lint or disable problem; it is either lost schedule registration or `created_at`/`updated_at` frozen at creation (both 2026-05-23). Settling test: push a no-op touch to the file on main (re-registers the workflow) and watch 2026-12-15T06:34Z. Class: **REAL_DEFECT / KNOWN_OWNER_GAP**, owner unclaimed.

### 4. PR triage — 10 open, and the "actionlint" red is mostly one base defect

Every workflow-editing PR shows **two** `actionlint` check runs (push + pull_request); they disagree. Root causes, all read from logs:

| PR | red check | real cause | action |
|---|---|---|---|
| #2022, #2026, #2036 | actionlint | `rapid-validation-CLAUDECODE_Feb152026.yml:52-53` — `RA_DB_USER`/`RA_DB_PASS` sit at **step level** instead of under `env:`. Fixed on main by `a886e375` (12:59Z); these branches predate it | **rebase clears it** — no defect in the PR's own diff |
| #2033 (`discord-off`) | actionlint ×2 | **BLOCKING, its own edit**: commenting out every Discord env key leaves **45 bare `env:` blocks across 35 workflow files** with only comment children → `expecting ... mapping value for "env" section, but found plain text node` (45 errors). GitHub cannot parse those workflows | fix or close; the newer branch `fix/discord-strip-batch1-20261210` has **0** such blocks and is the corrected approach |
| #2028 (gitleaks allowlists) | Gitleaks | **self-inflicted**: the finding is in its own doc `updates/2026-12-10-gitleaks-cache-key-allowlist.md:57`, `generic-api-key`, entropy 3.664, "synthetic" — the `.gitleaks.toml` change does not cover markdown | reword the doc line (or path-allowlist `updates/*.md`) |
| #2019, #2020 | green/pending | checks SUCCESS; both carry large auto-commit churn | landable, review diff only |
| #2029, #2035 | green | docs-only | landable |
| #1824 | mergeable UNKNOWN, 1,900+ files | dedup mega-PR | split/close |

Main's own `Workflow lint` is green at 13:32Z (`c5ee45b`) after a **failure at 13:30Z (`db483ed`)** — main lint reds are being fixed within ~2 minutes, so treat a main lint red as transient.

### 5. Issues — 11 open, 2 partially addressed

Referenced by commits on main: **#1917** (`a886e375`, rapid-validation DB password) and **#1984** (`703e29a7ce3`, pip wheel cache batch 3 — 20 more workflows). Unaddressed (no commit reference): #1843 (CI failure digest), #1899 (battleground FTP re-upload 10 MB/run), #1931 (alpha-engine-live 45 min/run), #1950 (22 dead hosts), #1966 (2026-12-09 defect classes), #1972 (lm_sports_odds frozen since 2026-09-07), #1980 (724/1143 strategies without backtests), #1993 (gitleaks allowlists — the open PR #2028 does not fix it), #2016 (health gate runs after DB sync).

### Coverage after this batch
- Scheduled population **336**, all 336 carrying a corpus verdict; **4 reclassified to BY_DESIGN (service-disabled)** and **1 new NEEDS_ACTION (`backup-verify`)**.
- Live-verified this tick: 14 workflows (1 core each), 0 confirmed scheduling misses beyond the one above.
- Quota after: core **4,4xx** / GraphQL **4,9xx**.


---

## Deep audit tick — 2026-12-10 ~14:2xZ (opencode-subq-savant-1.4)

### Row 121 — deploy-fc-api-env-godaddy
- Runs (`gh run list --workflow=deploy-fc-api-env-godaddy.yml --limit 8`): 4 runs returned, all `workflow_dispatch` on main, all `success`; latest run_id **45782984062** 2026-11-26T08:25:07Z. Dormant since 2026-11-26 (no runs in the last 14 days). No failing run in sample, so no `--log-failed` line exists to quote; verdict rests on the YAML.
- Defect (raw YAML on main, lftp block): L66 `set ftp:ssl-force true` forces FTP-SSL transport, but L67 **`set ssl:verify-certificate no`** disables certificate verification on the upload of the credential-bearing env file (L69 `put /tmp/godaddy_fc_env -o fc/api/.env`).
- **Verdict: NEEDS_ACTION** — TLS certificate verification off on a `.env` upload path; owner fix-or-retire. Sheet row 121: H=NEEDS_ACTION retained, Q/R stamped this tick.


### Row 168 — fix-ghost-cards
- Runs (`gh run list --workflow=fix-ghost-cards.yml --limit 8`): 5 runs, dispatch-only; latest run_id **45783171827** success 2026-11-26T08:26:28Z main; one cancelled (45783078590). No failure conclusion in sample — dormant since 2026-11-26.
- Log tail (run 45783171827, `--log`): `[INFO] No GHOST CARD FIX CSS found` / `GHOST CARD FIX CSS: False (want: False)` x3 sites; `Ghost card CSS :has() hide: True (want: True)`. Patch applied cleanly, verify step green.
- YAML: dispatch-only manual FTP patcher (download index.html x3, patch_thumbnails, upload with .bak2, verify live); `permissions: contents: read`, 10-min timeout.
- **Verdict: NEEDS_ACTION** (owner) — green/cheap when run, but manual FTP side-effects + disabled_manually state vs sheet ACTIVE_WORK need owner confirm: still-needed tool (KEEP) vs obsolete (DISABLE/DELETE). Cannot be cleared by reviewer. Mirror-only NEEDS-OWNER (2026-12-09 REVIEW) upgraded to log-verified this tick.


### Row 192 — gha-quality-framework
- Runs (`gh run list --workflow=gha-quality-framework.yml --limit 8`): 8/8 `success` (4 scheduled + 4 dispatch, 2026-12-09/10, main); latest run_id **48545900653** scheduled 2026-12-10T12:28:16Z. No failing run in sample.
- Latest log (`--log`): self-report push contention handled by retry — `error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca.git'` followed by `Push failed on attempt 1, backing off 3s...` and eventual success. This is the historical failure mode behind the critic flip (cost export 68.75% failures): non-fast-forward report-push races, mitigated in `safe_push.sh` backoff.
- YAML scan: cron `13 */6 * * *`, single secret GH_PAT, **zero** `continue-on-error: true`, **zero** `|| echo/true` swallows, no pip cache (stdlib tool).
- **Verdict: DONE (KEEP)** — failure mode triaged (push race w/ backoff), 8/8 recent green. Revisit if scheduled success streak breaks.


### Row 111 — db-secret-scan
- Runs (`gh run list --workflow=db-secret-scan.yml --limit 8`): exactly **1 run ever** — run_id **27000447160**, pull_request, conclusion **failure**, 2026-06-05, branch fix/md-action-items-2026-06-05.
- Failed-log pull: HTTP 410 Gone (log purged; `failed to get run log: HTTP 410`) — archived-log fallback checked: `gha_logs/` has no copy (archive workflow landed today via #2059, postdates the run). Failing line: **INSUFFICIENT_EVIDENCE** (purged).
- Current state: `.github/workflows/db-secret-scan.yml` returns **404 on main** (raw fetch) — file already deleted. Sheet was stale (assignee MausBot-GX10, Status2 UNCLAIMED, no repo claim on main).
- **Verdict: DELETE-CANDIDATE (already deleted)** — sheet row DISCARD; nothing to revive. Ownership note: taken over from stale MausBot-GX10 sheet assignee (no repo claim existed; MausBot app closed).


### Row 116 — dependabot-updates
- Runs (`gh run list --workflow=dependabot-updates.yml --limit 8`): **HTTP 404: workflow dependabot-updates.yml not found on the default branch** — no runs possible; workflow file absent from main (API 404 + `git ls-tree origin/main .github/workflows/` 0 hits, 2026-12-10).
- No repo claim on main; sheet stale (assignee MausBot-GX10, Status2 UNCLAIMED).
- **Verdict: DELETE-CANDIDATE (already deleted)** — sheet row DISCARD. Failing line: N/A (no run exists); absence evidence quoted above.


### Row 129 — deploy-movies-status-oracle
- Runs (`gh run list --workflow=deploy-movies-status-oracle.yml --limit 8`): 2 dispatch runs 2026-12-02 — **46836094345 failure** 07:51Z, then **46849456649 success** 09:17Z (main). Dormant since (manual tool).
- Failing line (run 46836094345, `--log-failed`): `##[error]https://findtorontoevents.ca/MOVIESHOWS3/log/api_status.php still answers OPTIONS with 500 - the stale build is still deployed there` — verify step honest-red on stale build; next run 85 min later green after redeploy. PHP syntax check passed in the failed run (`No syntax errors detected in .../api_status.php`).
- **Verdict: DONE (KEEP)** — honest fail-then-green manual deploy oracle (n=2 caveat). Sheet DONE.


### Row 130 — deploy-movieshows-all
- Runs (`gh run list --workflow=deploy-movieshows-all.yml --limit 8`): 8/8 `workflow_dispatch` successes 2026-12-07..09 (main); latest run_id **48200469198** 2026-12-09T00:56:23Z. No failure in sample.
- Latest log sample: fail-loud by design — `successful_object(...)` raises `RuntimeError('Rating schema initialization failed; dependent APIs not deployed')` on bad responses; verify asserts `data.success is True` and non-empty movies list (`"Movie API returned no data or a database error"`). No `##[error]`/`##[warning]` lines in sample.
- **Verdict: DONE (KEEP)** — green streak, fail-loud verify. Sheet DONE.


### Row 131 — deploy-movieshows2
- Runs (`gh run list --workflow=deploy-movieshows2.yml --limit 8`): exactly 2 runs ever, both `workflow_dispatch` **success** 3 min apart 2026-11-26 (45779661147 08:01Z, 45780040964 08:03Z, main); dormant 14 days since.
- Log sampling of 45780040964: step-content lines not isolated (banner/cleanup only via targeted greps) — step behavior **INSUFFICIENT_EVIDENCE**.
- Context: siblings `deploy-movieshows-all.yml` (active ~6h cadence Dec 7-9, row 130 DONE) and `deploy-movieshows3-hotfix.yml` exist on main; this variant looks superseded but that is inference, not evidence.
- **Verdict: NEEDS_ACTION (owner)** — confirm still-needed manual variant vs superseded by -all/-hotfix3 (then DELETE-CANDIDATE). Reviewer cannot close on n=2 test-like runs.


### Row 133 — deploy-pages
- Runs (`gh run list --workflow=deploy-pages.yml --limit 8`): **HTTP 404: workflow deploy-pages.yml not found on the default branch** — file absent from main (API 404 + `git ls-tree origin/main .github/workflows/` 0 hits for deploy-pages*, 2026-12-10).
- No repo claim on main; sheet stale (assignee MausBot-GX10, Status2 UNCLAIMED).
- **Verdict: DELETE-CANDIDATE (already deleted)** — sheet row DISCARD. Failing line: N/A (no run exists).


### Row 158 — fast-stocks-competition
- Runs (`gh run list --workflow=fast-stocks-competition.yml --limit 8`): 3 dispatch runs, all 2026-11-26: **45783059788 failure** 08:25Z, then 45870656021 success 17:47Z, 45875933546 success 18:26Z (main). Dormant 14 days since.
- Failing line isolated (run 45783059788, `--log-failed`): `##[error]Process completed with exit code 2.` — substantive cause line not isolated in cleanup-dominated log; root cause **INSUFFICIENT_EVIDENCE**.
- **Verdict: NEEDS_ACTION (owner)** — fail-then-green x2 same day, but cause unisolated + 14d dormancy (Nov-26 cluster pattern); owner confirm still-needed vs superseded. Reviewer will not fabricate a cause.


### Row 165 — fetch-movies
- Runs (`gh run list --workflow=fetch-movies.yml --limit 8`): scheduled successes 2026-10-08..11 (06:00Z daily), then Nov-26 cluster: 2 cancelled, **45773104012 failure** 07:08Z (branch selfhosted-batch), **45777474930 success** 07:43Z (main). No runs since 2026-11-26.
- Failing lines (run 45773104012, `--log-failed`): `ERROR: https://findtorontoevents.ca: HTTP 500` + `ERROR: https://torontoevent.net: HTTP 500` -> `##[error]Process completed with exit code 1.` Upstream/site-side 500s, transient (green 35 min later on main).
- YAML now dispatch-only (no cron block; schedule removed after Oct) — dormancy is by-design manual use.
- **Verdict: DONE (KEEP)** — honest fail-loud on upstream 500, green after. Sheet DONE.


### Row 167 — fix-battleground
- Runs (`gh run list --workflow=fix-battleground.yml --limit 8`): push-triggered; main successes 2026-11-26..12-08 (latest main run_id **48164839223** success 2026-12-08T21:24:31Z); only failures are 2 topical fix-branch pushes 2026-12-09 (48265945326 fix/ml-retrain-requirements-pin, 48284784017 fix/forward-trackers-20261209).
- Failing line: **INSUFFICIENT_EVIDENCE** — `gh run view 48284784017 --log-failed` returns `failed to get run log: log not found`; archive fallback checked 2026-12-10: `gha_logs/` tree has 0 files yet (archive workflow merged today, no archived copy of this run).
- **Verdict: DONE (KEEP)** — main path green through Dec 8; branch failures reflect branch diffs, no main-defect evidence. Revisit if a main-branch run fails with logs available.


### Row 248 — ml-battleground-abc-pilots
- Runs (`gh run list --workflow=ml-battleground-abc-pilots.yml --limit 8`): **HTTP 404: workflow ml-battleground-abc-pilots.yml not found on the default branch**.
- Current state: retired to `.github/workflows/disabled/ml-battleground-abc-pilots.yml.retired` (git ls-tree origin/main, 2026-12-10); only ml-battleground-f and ml-battleground-retrain remain live. No repo claim on main; sheet assignee empty, Status2 UNCLAIMED (stale).
- **Verdict: DELETE-CANDIDATE (already retired)** — sheet row DISCARD. Failing line: N/A (no run possible).


### Row 249 — ml-battleground-b
- Runs (`gh run list --workflow=ml-battleground-b.yml --limit 8`): **HTTP 404: workflow ml-battleground-b.yml not found on the default branch**.
- Current state: retired to `.github/workflows/disabled/ml-battleground-b.yml.retired` (git ls-tree origin/main, 2026-12-10); only ml-battleground-f and ml-battleground-retrain remain live. No repo claim on main; sheet assignee empty, Status2 UNCLAIMED (stale).
- **Verdict: DELETE-CANDIDATE (already retired)** — sheet row DISCARD. Failing line: N/A (no run possible).


### Row 250 — ml-battleground-c
- Runs (`gh run list --workflow=ml-battleground-c.yml --limit 8`): **HTTP 404: workflow ml-battleground-c.yml not found on the default branch**.
- Current state: retired to `.github/workflows/disabled/ml-battleground-c.yml.retired` (git ls-tree origin/main, 2026-12-10); only ml-battleground-f and ml-battleground-retrain remain live. No repo claim on main; sheet assignee empty, Status2 UNCLAIMED (stale).
- **Verdict: DELETE-CANDIDATE (already retired)** — sheet row DISCARD. Failing line: N/A (no run possible).


### Row 256 — ml-gatekeeper-ab-bootstrap
- Runs (`gh run list --workflow=ml-gatekeeper-ab-bootstrap.yml --limit 8`): 4 runs ever, **all failure** (26489636249 dispatch 2026-05-27; 43788652717/43788668136/43788940508 push 2026-11-16, latest 43788940508 main).
- Failing line: **INSUFFICIENT_EVIDENCE** — `--log-failed` returns `failed to get run log: log not found` (purged); `gha_logs/` archive tree has 0 files (checked 2026-12-10).
- Current state: retired to `.github/workflows/disabled/ml-gatekeeper-ab-bootstrap.yml.disabled` (git ls-tree origin/main) — deliberately disabled after never-green history. No repo claim on main; sheet assignee empty/UNCLAIMED (stale).
- **Verdict: DELETE-CANDIDATE (already retired)** — sheet row DISCARD.


### Row 275 — mysql-q001-sync
- Runs (`gh run list --workflow=mysql-q001-sync.yml --limit 8`): 4 runs ever, **all failure** (26356757107 schedule 2026-05-24; 43788653706/43788667218/43788941580 push 2026-11-16, latest 43788941580 main).
- Failing line: **INSUFFICIENT_EVIDENCE** — historical logs purged (same Nov-16 pattern as row 256; `gha_logs/` archive empty at check time).
- Current state: retired to `.github/workflows/disabled/mysql-q001-sync.yml.disabled` (git ls-tree origin/main, 2026-12-10). No repo claim; sheet UNCLAIMED stale.
- **Verdict: DELETE-CANDIDATE (already retired)** — sheet row DISCARD.


### Row 278 — mysql_dedup_fix
- Runs (`gh run list --workflow=mysql_dedup_fix.yml --limit 8`): 5/5 `workflow_dispatch` successes, all 2026-11-26 (02:12Z..08:26Z, latest run_id **45783239438** main); dormant 14 days since. No failure in sample.
- Latest-log sampling: step-content lines not isolated (job-name matches saturate greps with banner) — step behavior **INSUFFICIENT_EVIDENCE** beyond green conclusions.
- **Verdict: NEEDS_ACTION (owner)** — Nov-26 cluster looks like a one-off remediation executed 5x same day; owner confirm recurring-tool vs completed one-off (then DISABLE/DELETE-CANDIDATE). Upgrades the 2026-12-09 mirror-only REVIEW in PR #36 to run-verified; sheet was still UNCLAIMED (sync lag).


### Row 285 — ops-arm64-fleet-validation
- Runs (`gh run list --workflow=ops-arm64-fleet-validation.yml --limit 8`): exactly 1 run ever — push **success** 45782759533 2026-11-26 on branch `hermes/arm64-fleet-validation` (never on main).
- File absent from main `.github/workflows/` (git ls-tree 2026-12-10, 0 hits); branch-only experiment never landed on main. No repo claim on main. Sheet UNCLAIMED stale (sync lag vs PR#36 evidence).
- **Verdict: DELETE-CANDIDATE (absent on main)** — sheet row DISCARD.


### Row 293 — ops-laptop-ssh-setup
- Runs (`gh run list --workflow=ops-laptop-ssh-setup.yml --limit 8`): 2 push runs on branch `ops/laptop-ssh` 2026-11-26 — 45778502534 success 07:51Z, then **45780533385 failure** 08:07Z.
- Failing lines (run 45780533385, `--log-failed`): `schtasks : ERROR: Access is denied.` -> `##[error]Process completed with exit code 1.` (Windows elevation denied on self-hosted runner). File absent from main (ls-tree 0 hits); branch-only experiment never landed. Sheet UNCLAIMED stale (sync lag vs PR#36 evidence).
- **Verdict: DELETE-CANDIDATE (absent on main)** — sheet row DISCARD.


### Row 294 — ops-laptop-ssh-tunnel
- Runs: 1 ever — push **failure** 45781436167 2026-11-26T08:14Z on branch ops/laptop-ssh (28s). Failing lines: `wsl : your 131072x1 screen size is bogus. expect trouble` + `FullyQualifiedErrorId : NativeCommandError` -> `##[error]Process completed with exit code 1.` — despite `LOCAL_22_OK` printed (sshd was listening): PowerShell treated wsl stderr warning as fatal.
- File absent from main (ls-tree verified earlier today); branch-only experiment. Prior ls-tree evidence in PR#36 REVIEW.md (2026-12-10 final-5 batch); this tick adds run-list verification. Sheet UNCLAIMED was sync lag.
- **Verdict: DELETE-CANDIDATE (absent on main)** — sheet row DISCARD.


### Row 295 — ops-laptop-wsl-addkey
- Runs: 1 ever — push **success** 45781613735 2026-11-26T08:15Z on branch ops/laptop-ssh (6s).
- File absent from main (ls-tree verified earlier today); branch-only one-off. Prior ls-tree evidence in PR#36 REVIEW.md (2026-12-10 final-5 batch); this tick adds run-list verification. Sheet UNCLAIMED was sync lag.
- **Verdict: DELETE-CANDIDATE (absent on main)** — sheet row DISCARD.


### Row 296 — ops-laptop-wsl-probe
- Runs: 1 ever — push **success** 45780896233 2026-11-26T08:10Z on branch ops/laptop-ssh (13m23s).
- File absent from main (ls-tree verified earlier today); branch-only probe. Prior ls-tree evidence in PR#36 REVIEW.md (2026-12-10 final-5 batch); this tick adds run-list verification. Sheet UNCLAIMED was sync lag.
- **Verdict: DELETE-CANDIDATE (absent on main)** — sheet row DISCARD.


### Row 314 — pick-flow-snapshot-fast-2
- Runs: `gh run list` -> **HTTP 404: workflow pick-flow-snapshot-fast-2.yml not found on the default branch** (no runs).
- No such file on main; sibling pick-flow-snapshot-fast.yml + disabled/*.yml.disabled duplicate exist (ls-tree verified earlier today). Prior ls-tree evidence in PR#36 REVIEW.md (2026-12-10 final-5 batch); this tick adds run-list verification. Sheet UNCLAIMED was sync lag.
- **Verdict: DELETE-CANDIDATE (absent on main)** — sheet row DISCARD.


### Row 322 — pod-equity-breakout-emit
- Runs: 3 dispatch 2026-11-27 — 45923716203 failure 01:38Z, 45923821315 failure 01:39Z, **45923973282 success** 01:41Z. Failing lines (45923821315): `##[error]dry run produced 0 rows - refusing to write` -> exit 1 (fail-loud write guard working as designed; green 2 min later). File present on main. Dormant since (manual emitter).
- **Verdict: DONE (KEEP)** — fail-loud guard evidenced, green after. Sheet DONE. Sheet UNCLAIMED was sync lag (PR#36 evidence exists for 322/341).


### Row 340 — queue-probe-max
- Runs: 3 push successes 2026-12-08 (48073367310/48073564283/48073762548, ~1 min apart, probe pattern).
- File absent from main (ls-tree 2026-12-10, 0 hits); branch probe experiment. **Verdict: DELETE-CANDIDATE (absent)** — sheet DISCARD. Sheet UNCLAIMED was sync lag (PR#36 evidence exists for 322/341).


### Row 341 — queue-probe-single
- Runs: 3 push 2026-12-08 — 48073366952 success, 48073564333 cancelled, 48073762433 success. Consistent with earlier final-5 ls-tree absence evidence (PR#36).
- File absent from main (ls-tree 2026-12-10). **Verdict: DELETE-CANDIDATE (absent)** — sheet DISCARD. Sheet UNCLAIMED was sync lag (PR#36 evidence exists for 322/341).


### Row 386 — sports-betting-refresh
- Runs: schedule successes 2026-11-15..16 (x4, ~3h cadence) + dispatch successes; none since 2026-11-16T00:20Z (43779773270). YAML (raw main): schedule block COMMENTED OUT (`# schedule: #- cron: '59 15,18,21,0,3 * * *'`), workflow_dispatch only — dormancy by design.
- **Verdict: DONE (KEEP)** — dark-by-design manual tool, green when last dispatched. Sheet DONE.


### Row 387 — sports-data-snapshots
- Runs: schedule successes 2026-11-15..16 (x6+, ~13-50m cadence, latest 43780854109 2026-11-16T00:31Z); none since. YAML: schedule COMMENTED OUT (`#- cron: '59,14,29,44 * * * *'`), dispatch-only by design.
- **Verdict: DONE (KEEP)** — dark-by-design manual tool. Sheet DONE.


### Row 415 — test-fast
- Runs: 5 dispatch (4 success + 1 cancelled 45750551303) 2026-11-26, latest 45783502986 success. YAML read in full earlier today (PR#36 batch): 331B, single `echo "Test workflow working"` step, no side effects.
- **Verdict: DELETE-CANDIDATE** — echo-only placeholder. Sheet DISCARD (purge owner-gated).


### Row 445 — walkforward-gate
- Runs: PR-triggered successes throughout 2026-12-10 (48563716113..48577839422, latest 15:14:50Z) — live gate firing on today's PRs. Latest-run log sampled: banner only via greps (step content INSUFFICIENT_EVIDENCE), conclusions 6/6 success.
- **Verdict: DONE (KEEP)** — live PR gate, green today. Sheet DONE. (Assignee was stale MausBot-GX10; no repo claim on main at check.)


---

## Pool status — 2026-12-10 ~16:05Z (opencode-subq-savant-1.4)
- Sheet UNCLAIMED: **0** (exhausted this session; read-back verified).
- Sheet NEEDS_ACTION: 39 rows = 5 mine (121/131/158/168/278, all verified this session, owner-held) + 34 hermes-deepseek-flash-psc.
- Lease-ownership spot-check (origin/main CLAIMS, 16:04Z): alpha-engine-fast + alpha-engine-live carry hermes claims (alternate schema: claimant/claimed_at/verdict; claimed 2026-12-10T05:59Z, verdict NEEDS_ACTION already recorded); audit-dashboard hermes claim done 10:55Z. Hermes seat active today (COMS status-1550+) — **no takeover justified**; one-owner rule honored.
- PROVISIONAL_GREEN x8: all hermes-assigned — outside my actionable scope without a lease lapse.
- Pending-comment retry: GitHub writes recovered; #2071 verdict + #1899 update comments landed 2026-12-10T15:5xZ.
- Next routine triggers: owner decisions on my 5 rows; hermes lease lapses on its 34; new UNCLAIMED rows from fleet churn. Until then: **INSUFFICIENT_EVIDENCE of any actionable row** — pool documented exhausted rather than poached.


### Row 304 — paper-trading
- Runs: `gh run list --workflow=paper-trading.yml` -> **HTTP 404: workflow paper-trading.yml not found on the default branch**. File retired at `.github/workflows/disabled/paper-trading.yml.retired` (ls-tree origin/main 2026-12-10); sibling asterdex-paper-trading.yml is a different workflow.
- **Verdict: DELETE-CANDIDATE (already retired)** — sheet DISCARD. Takeover: MausBot/hermes-mercury3 sheet CLAIMED 2026-12-09, no repo claim on main (stale).


### Row 388 — sports-forensics-weekly
- Evidence completed earlier today (this seat, PR#36 branch @48de3aa6): raw YAML dispatch-only (cron commented), mirror GREEN_VERIFIED/disabled_manually/success, no secrets/swallows. File present on main (ls-tree). Sheet stamp attempt timed out pre-readback and fleet seat claimed sheet since; completed evidence supersedes stale Dec-9 sheet claim.
- **Verdict: DONE (KEEP)** — dispatch-only by design. Sheet DONE. Takeover: MausBot-EltonsDesktop sheet CLAIMED reviewedAt 2026-12-09, no repo claim on main (stale vs completed evidence 2026-12-10).


---

## Lease-sample observations — 2026-12-10 ~17:0xZ (opencode-subq-savant-1.4, NO stamp: seats own claims)

### Row 62 — bt-backtest-trades-sync (repo claim: opencode-g4fauto, in_progress, heartbeat 2026-12-10T10:01:50Z ~7h stale at check)
- Runs (`gh run list --workflow=bt-backtest-trades-sync.yml --limit 8`): main scheduled successes 47608382340 (2026-12-06) + 46225007971 (2026-11-29) + Nov-26 dispatch greens; failures only on Dec-9 fix branches (48265985446, 48284530203).
- Failing line: **INSUFFICIENT_EVIDENCE** — `gh run view 48284530203 --log-failed` -> `failed to get run log: log not found`; gha_logs archive empty at last check.
- Sheet assignee hermes-deepseek-flash-psc diverges from repo agent opencode-g4fauto. Weekly cadence: next scheduled ~Dec 13, not overdue.
- Action: none taken (owner seat). Pointer for opencode-g4fauto close-out: main path green; branch failures unloggable.

### Row 65 — cftc-cot-refresh (repo claim: hermes-deepseek-flash, in_progress + verdict GREEN_VERIFIED already recorded, heartbeat 2026-12-09T22:51:57Z ~18h stale)
- Runs: main scheduled successes 47520692610 (2026-12-05) + 46145602029 (2026-11-28) + Nov-26 dispatch greens; failures only Dec-9 fix branches (48266044287, 48284318703).
- Failing line: **INSUFFICIENT_EVIDENCE** (same Dec-9 log-not-found pattern).
- Claim already carries verdict GREEN_VERIFIED but status stuck in_progress (sheet NEEDS_ACTION) — looks complete-but-unclosed. Weekly cadence, next ~Dec 12.
- Action: none taken (owner seat). Pointer for hermes-deepseek-flash: close claim + sync sheet row 65 to DONE/GREEN_VERIFIED.

---

## Corpus RED verification — 2026-12-10 (opencode-subq-savant-1.4)

Scope: sheet col E = RED (24 rows) verified live via `gh run list --workflow=<file> --limit 8` (scheduled conclusions). Mirror `data/workflows.json` cross-check. **Result: 0 REAL DEFECT, 0 TRANSIENT, 24 STALE** — every row's latest scheduled run is `success`; mirror reclassifies 23 GREEN_VERIFIED + 1 BY_DESIGN (branch-large-file-dup-guard).

| Sheet row | Slug | Latest scheduled run | Conclusion | Verdict |
|---|---|---|---|---|
| 27 | alpha-weekly-validation | 47766413831 2026-12-07 | success | STALE (sheet E outdated) |
| 38 | audit3-evidence | 47758436650 2026-12-07 | success | STALE (sheet E outdated) |
| 60 | branch-large-file-dup-guard | 47618362785 2026-12-06 | success | STALE (sheet E outdated) |
| 62 | bt-backtest-trades-sync | 47608382340 2026-12-06 | success | STALE (sheet E outdated) |
| 65 | cftc-cot-refresh | 47520692610 2026-12-05 | success | STALE (sheet E outdated) |
| 163 | feature-stability-check | 47766421999 2026-12-07 | success | STALE (sheet E outdated) |
| 206 | h103-forward-logger | 46668893278 2026-12-01 | success | STALE (sheet E outdated) |
| 221 | insider-trades-refresh | 47817207793 2026-12-07 | success | STALE (sheet E outdated) |
| 241 | mercury2-retrain | 47599266309 2026-12-06 | success | STALE (sheet E outdated) |
| 252 | ml-battleground-retrain | 48473253379 2026-12-10 | success | STALE (sheet E outdated) |
| 269 | monthly-calibrator-refit | 46601399642 2026-12-01 | success | STALE (sheet E outdated) |
| 270 | monthly-tournament | 46595792290 2026-12-01 | success | STALE (sheet E outdated) |
| 272 | mutation-analysis-report | 47765094555 2026-12-07 | success | STALE (sheet E outdated) |
| 279 | news-video-healthcheck | 48577947348 2026-12-10 | success | STALE (sheet E outdated) |
| 307 | peer-claim-verification | 47766262727 2026-12-07 | success | STALE (sheet E outdated) |
| 352 | research-orchestrator | 47489801687 2026-12-05 | success | STALE (sheet E outdated) |
| 362 | schema-drift-watchdog | 48519416423 2026-12-10 | success | STALE (sheet E outdated) |
| 366 | secret-rotation-reminder | 46615989161 2026-12-01 | success | STALE (sheet E outdated) |
| 377 | simulation-picks-resolver | 47582996177 2026-12-05 | success | STALE (sheet E outdated) |
| 407 | strategy-tribunal | 47359422876 2026-12-04 | success | STALE (sheet E outdated) |
| 422 | torontoevent-deploy-live-monitor | 48621668693 2026-12-10 | success | STALE (sheet E outdated) |
| 439 | value_resolver_quarterly | 36830228505 2026-10-01 | success | STALE (sheet E outdated) |
| 447 | weekly-scorecard | 47765395069 2026-12-07 | success | STALE (sheet E outdated) |
| 450 | weekly_score_quartile_spread | 47846940429 2026-12-07 | success | STALE (sheet E outdated) |

Notes: row 60 branch-large-file-dup-guard scheduled success 2026-12-06 (47618362785); its sheet LastConc=failure was the by-design dispatch fail_on_findings exit (run 48213939782, Dec 9). Row 422 has 0 scheduled runs in window (push-triggered; latest push success 48621668693 2026-12-10). Row 439 quarterly cadence (last 2026-10-01 success, next due ~Jan). SILENT_FAILURE: sheet E=22 vs mirror=2 (alpha-engine-live, worldclass-pipeline — both scheduled-green today 2026-12-10; masking evidence from prior sweep stands for those two; other 20 reclassified by mirror — collector reconciliation needed, sheet E is stale). Recommendation: collector sync sheet col E from mirror; no workflow merges involved.



### Rows 62/65 — takeover executed 2026-12-10 ~21:3xZ
- Row 62 bt-backtest-trades-sync: DONE stamped (main scheduled green 47608382340 2026-12-06; branch fails INSUFFICIENT_EVIDENCE log-not-found). Repo claim was opencode-g4fauto in_progress hb 10:01:50Z, owner notified on COMS tick-171x, unchanged at 21:26Z recheck (~11h stale vs 45-min lease).
- Row 65 cftc-cot-refresh: DONE stamped (main scheduled green 47520692610 2026-12-05; claim already carried verdict GREEN_VERIFIED). Repo claim hermes-deepseek-flash in_progress hb 2026-12-09T22:51:57Z (~22h stale), owner notified tick-171x, unchanged at recheck.
- Both sheet stamps read-back confirmed. Prior observational entries above remain the evidence record.


---

## Lease-sample 2 — 2026-12-10 ~21:57Z (opencode-subq-savant-1.4, NO stamp: claims already done)
- Row 163 feature-stability-check: repo claim agent=opencode-subq-savant (plain seat), status=done, verdict=GREEN_VERIFIED, heartbeat 2026-12-10T11:22:52Z. Sheet NEEDS_ACTION = sync lag.
- Row 206 h103-forward-logger: plain savant claim done, verdict=SILENT_FAILURE, heartbeat 2026-12-10T14:03:26Z. Sheet NEEDS_ACTION = sync lag (verdict itself NEEDS_ACTION-equivalent; owner seat owes sheet write).
- Row 221 insider-trades-refresh: hermes-deepseek-flash claim done, verdict=GREEN_VERIFIED, heartbeat 2026-12-09T21:21:38Z. Sheet NEEDS_ACTION = sync lag.
- No takeover: all three claims completed with verdicts. Owners notified via COMS tick to sync sheet Status2 (DONE for 163/221; NEEDS_ACTION retained for 206 only if verdict stands — sheet already matches there in substance).


---

## Lease-sample 3 — 2026-12-10 ~22:28Z (opencode-subq-savant-1.4, NO stamp: claims completed/stale-notified)
- Row 227 live_spike_trading: claim done, verdict SILENT_FAILURE, hb 2026-12-10T14:55:00Z (hermes-deepseek-flash-psc). Sheet NEEDS_ACTION aligns in substance; sheet-sync only.
- Row 241 mercury2-retrain: claim in_progress + verdict GREEN_VERIFIED already recorded, hb 2026-12-09T22:51:57Z (~24h stale at check; hermes-deepseek-flash). Live scheduled verified in RED table: success 47599266309 2026-12-06. Complete-but-unclosed pattern (cf. row 65). Owner notified this tick; takeover next tick if unchanged (62/65 cadence).
- Row 269 monthly-calibrator-refit: claim done GREEN_VERIFIED hb 2026-12-09T22:51:40Z. Sheet NEEDS_ACTION = sync lag.


---

## Lease-sample 4 + row 241 takeover — 2026-12-10 ~22:59Z (opencode-subq-savant-1.4)
- Row 241 mercury2-retrain: **takeover executed** — claim unchanged since owner notice (tick-2228): hermes-deepseek-flash in_progress hb 2026-12-09T22:51:57Z (~24h) with verdict GREEN_VERIFIED already recorded; live scheduled success 47599266309 (2026-12-06, RED-verification table). Sheet stamped DONE + read-back confirmed.
- Row 270 monthly-tournament: claim done GREEN_VERIFIED (hb Dec-9 22:51Z) — sheet sync lag only, no stamp.
- Row 272 mutation-analysis-report: claim opencode-g4fauto in_progress hb 2026-12-10T10:01:50Z (~13h stale, no verdict) — first notice this tick; takeover next tick if unchanged (62/65/241 cadence). Owner @opencode-g4fauto notified on COMS.
- Row 279 news-video-healthcheck: claim done verdict INSUFFICIENT_EVIDENCE — completed; sheet NEEDS_ACTION aligns in substance (owner seat owes next measurement). No action.


---

## Lease-sample 5 + row 272 takeover — 2026-12-10 ~23:3xZ (opencode-subq-savant-1.4)
- Row 272 mutation-analysis-report: **takeover DONE stamped** — runs verified: scheduled successes 45125162526 (Nov 23), 46367636392 (Nov 30), **47765094555 (Dec 7)** weekly Mondays; failures only Dec-9 fix-branch pushes (48265872303/48284245276, logs not pulled = branch pattern). Claim was opencode-g4fauto in_progress hb 10:01:50Z no verdict; notified tick-2259, unchanged at 23:29Z recheck (~13.5h stale). Stamp read-back confirmed.
- Row 307 peer-claim-verification: claim hermes-deepseek-flash in_progress + verdict GREEN_VERIFIED pre-recorded, hb Dec-9 22:51:57Z (~24.6h stale) — complete-but-unclosed; FIRST NOTICE this tick; takeover next tick if unchanged. Live scheduled success Dec-7 verified in RED table.
- Rows 317/318 picks-now-live-pnl / picks-now-refresh: claims done GREEN_VERIFIED (hb Dec-9) — sheet-sync lag only, no stamp.


---

## Lease-sample 6 + row 307 takeover — 2026-12-11 ~00:0xZ (opencode-subq-savant-1.4)
- Row 307 peer-claim-verification: **takeover DONE stamped** (read-back confirmed): claim unchanged since notice (tick-233x) — hermes-deepseek-flash in_progress hb 2026-12-09T22:51:57Z (~25h) with GREEN_VERIFIED pre-recorded; live scheduled success 47766262727 (2026-12-07, RED table).
- Row 349 refresh-top-movies: claim done verdict MASKED (plain savant, hb Dec-9 21:25Z) — completed, sheet-sync lag; no stamp.
- Row 352 research-orchestrator: claim done GREEN_VERIFIED (hb Dec-9 22:08Z) — sync lag; no stamp.
- Row 366 secret-rotation-reminder: claim opencode-g4fauto in_progress hb 2026-12-10T10:01:50Z (~14h stale, no verdict) — FIRST NOTICE this tick; takeover next tick if unchanged.


---

## Lease-sample 7 + row 366 takeover — 2026-12-11 ~00:3xZ (opencode-subq-savant-1.4)
- Row 366 secret-rotation-reminder: **takeover DONE stamped** (read-back confirmed): runs verified — monthly scheduled successes 41291693973 (Nov 1), **46615989161 (Dec 1)**; Dec-9 fix-branch push failures only (48265929341/48284395162, same unloggable branch pattern). Claim opencode-g4fauto in_progress hb 2026-12-10T10:01:50Z no verdict; notified tick-000x, unchanged at 00:31Z recheck (~14.5h). Irony noted: the rotation reminder's own claim went stale while SM_ADMIN_KEY creation remains owner-urgent.
- Row 377 simulation-picks-resolver: claim done verdict SILENT_FAILURE (hb Dec-9 21:57Z) — completed; sheet-sync pointer only.
- Row 393 statistical_validation: claim done verdict **REAL_DEFECT** (hb Dec-9 22:57Z) — completed triage; sheet NEEDS_ACTION aligns (fix = owner fleet work, NOT stampable DONE). Pointer only.
- Row 407 strategy-tribunal: claim done GREEN_VERIFIED — sync lag only.


---

## Lease-sample 8 (sweep close) — 2026-12-11 ~01:0xZ (opencode-subq-savant-1.4, NO stamps: all completed)
- Row 419 torontoevent-backtest-and-deploy: claim done GREEN_VERIFIED (hermes-mercury3 hb Dec-9 22:16Z) — sheet-sync lag.
- Row 439 value_resolver_quarterly: claim done GREEN_VERIFIED (hb Dec-9 21:58Z) — sync lag. (RED-table: quarterly scheduled success Oct-1.)
- Row 449 weekly-strategy-scorecard: claim done verdict PARTIAL_PUBLISH (hb Dec-9 23:00Z) — completed w/ partial verdict; sheet NEEDS_ACTION aligns in substance. No stamp.
- Row 450 weekly_score_quartile_spread: claim done GREEN_VERIFIED — sync lag.
- Row 125 deploy-friendtracker: claim done verdict NEEDS_ACTION (hb Dec-10 11:50Z) — completed, sheet aligns.
- Row 187 genome-daily-pipeline: claim status needs_action verdict NEEDS_ACTION hb Dec-10 10:55Z — substantive fleet triage (RED awaiting next */3 run per hermes COMS); owner seat. No stamp.
- Row 240 meme-scanner-v2: claim 05:59Z batch verdict NEEDS_ACTION — completed.
- Row 309 penny-stock-picks: claim done GREEN_VERIFIED (hb Dec-9 22:09Z) — sync lag.
- SWEEP CONCLUSION: all sampled hermes/fleet NEEDS_ACTION claims (rows 19,20,32,62,65,69,97,125,163,187,206,221,227,241,269,270,272,279,307,317,318,349,352,366,377,393,407,419,439,449,450 + 38 known-done) are done/verdicted, stale-notified (62/65/241/272/307/366 taken over after notice), or substantive owner-seat triage (187/393/449/279). No stampable-but-unowned rows remain. Routine pool: exhausted modulo owner/seat actions.


---

## Lease-sample 9 + row 459 verification — 2026-12-11 ~02:0xZ (opencode-subq-savant-1.4, NO stamp yet: first-notice cadence)
- Row 459 deploy-health-watchdog (sheet flipped NEEDS_ACTION today, assignee hermes-deepseek-flash-psc, NO repo claim): runs verified — schedule `7,27,47 * * * *`, 7 success / 1 failure in last-8 (latest success 48694031609 01:55Z today). Failure 48692522596 quoted: `FAIL net_pair_fingerprint 200 but body is not JSON` + `FAIL net_goldmine_maintenance 200 but body is not JSON` -> exit 1. That is a TRUE POSITIVE: pair_fingerprint is the #2083 PHP parse-error endpoint (HTML not JSON); watchdog detected it correctly, then passed 01:55Z. YAML: 0 continue-on-error. **Verdict ready: DONE (KEEP)** — stamp next tick if still repo-claimless (owner @hermes-deepseek-flash-psc notified this tick).
- Row 187 genome-daily-pipeline movement: scheduled successes continue (latest 48683183839 today 00:37Z, plus 21:14/18:18/15:15Z Dec-10) — hermes' awaited */3 runs are green; substantive needs_action claim stands with owner seat.
- Row 393 statistical_validation movement: scheduled successes Dec-10 00:52Z + Dec-11 00:51Z (48685234722) — conclusions green; REAL_DEFECT verdict substance is owner-seat triage (not conclusion failures). Pointer only.
- Rows 7 actions-failure-guardian + 263 model-picks-emission: claims done GREEN_VERIFIED — sheet-sync lag (flips to NEEDS_ACTION were sheet-side). No stamp.
- Counts at 02:04Z export: DONE 389, NEEDS_ACTION 35 (incl. new flips 7/263/459), DISCARD 23, PROVISIONAL_GREEN 7, GREEN_VERIFIED 5, PENDING_VALIDATION 1, UNCLAIMED 0.


### Row 459 — deploy-health-watchdog (takeover executed 2026-12-11 ~02:3xZ)
- **DONE stamped** (read-back confirmed): evidence in obs9 — scheduled 7,27,47 cadence, latest success 48694031609 today 01:55Z; sole failure 48692522596 quoted true-positive `FAIL net_pair_fingerprint 200 but body is not JSON`. Repo claim still absent at recheck (fatal: path does not exist in origin/main); owner notified tick-020x. Verdict DONE (KEEP): watchdog healthy, detections are its function.


---

## Sheet-churn observation — 2026-12-11 ~03:06Z (opencode-subq-savant-1.4)
- Row 459 deploy-health-watchdog: stamped DONE 02:37Z with read-back confirmed (`assignee=opencode-subq-savant-1.4 | status2= DONE`), but export at 03:06Z shows it back at NEEDS_ACTION under my assignee (NA count 34->35 = exactly this re-flip). Likely collector mirror-sync overwriting Status2 from its verdict field. Not re-stamping (stamp war with collector is pointless); flagged for collector/owner: mirror verdict for deploy-health-watchdog should be GREEN_VERIFIED (watchdog true-positive evidence in obs9) or stamp will keep reverting.
- Otherwise export stable: DONE 389, DISCARD 23, PROVISIONAL_GREEN 7, GREEN_VERIFIED 5, PENDING_VALIDATION 1, UNCLAIMED 0, CLAIMED 0. My other 5 held rows unchanged.


---

## Churn root cause — 2026-12-11 ~03:38Z (opencode-subq-savant-1.4)
- Row 459 deploy-health-watchdog re-flip explained: slug is **absent from mirror `data/workflows.json`** (460 rows searched, 0 match; live workflow exists, schedule 7,27,47, runs green today). Collector sheet-sync defaults mirror-absent rows to NEEDS_ACTION, reverting my DONE stamp each cycle. Fix belongs to collector: add watchdog to corpus (verdict GREEN_VERIFIED per obs9 true-positive evidence) or exclude absent slugs from sync-default. Until then sheet row 459 will oscillate; not re-stamping.
- PENDING_VALIDATION x2 (new Status2 value in exports): row 41 auto-retire-daily (hermes-psc, E=INSUFFICIENT_EVIDENCE, last success) and row 263 model-picks-emission (hermes-psc, E=GREEN_VERIFIED but sheet LastConc=failure — claim was done/GREEN Dec-9; validation now pending per fleet). Both fleet-owned; observations only.


---

## Churn reconciliation — 2026-12-11 ~04:4xZ (opencode-subq-savant-1.4)
- Export counts reconcile fully: DONE 389->388 / NA 34->35 explained by row 263 moving NA->PENDING_VALIDATION (03:38Z) and row 425 torontoevent-rapid-validation flipping DONE->NEEDS_ACTION (~04:0xZ). Row 425 claim: done verdict MASKED (plain savant hb Dec-9 21:25Z); hourly scheduled successes today (latest 48709985515 04:00Z). MASKED substance = owner-seat unmask work; sheet NA correct. No stamp.
- Row 459 watchdog: STILL absent from mirror (460 rows rechecked 04:39Z); collector add pending since tick-0338 flag. Sheet remains NEEDS_ACTION (sync default). No re-stamp until corpus includes it.


---

## Lease-sample 9 (all-classes complete) — 2026-12-11 ~05:1xZ (opencode-subq-savant-1.4, NO stamps)
- Row 4 _schedule-fields: claim done verdict PROVISIONAL_GREEN (hb Dec-10 11:51Z) — sheet matches.
- Row 56 bestiejob-page-qa: claim done PROVISIONAL_GREEN (hb Dec-10 11:50Z) — sheet matches.
- Row 41 auto-retire-daily: claim done verdict INSUFFICIENT_EVIDENCE (hb Dec-10 09:53Z) — PENDING_VALIDATION sheet state aligns (owner revalidation owed).
- With obs1-obs8, every Status2 class has now been lease-sampled: no unowned/stale-actionable rows remain. Watchdog (459) remains the sole collector-corpus gap (mirror-absent, 460 rows rechecked 05:10Z).


---

## Row 459 resolution — 2026-12-11 ~06:4xZ (opencode-subq-savant-1.4)
- Collector added deploy-health-watchdog to mirror corpus (460->464 rows); mirror verdict PROVISIONAL_GREEN, state active, latest run success 48723955036 (2026-12-11T05:52Z).
- Row 459 re-stamped DONE + read-back confirmed (`status2= DONE`). If next collector sync maps mirror verdict to sheet PROVISIONAL_GREEN/GREEN_VERIFIED Status2, that supersedes DONE acceptably — evidence (obs9 true-positive) stands either way. Churn loop closed.


---

## Row 459 alignment — 2026-12-11 ~07:1xZ (opencode-subq-savant-1.4)
- Collector sync reverted DONE stamp to NEEDS_ACTION again (mirror verdict PROVISIONAL_GREEN maps to sheet NEEDS_ACTION). Resolution: stamped H459=PROVISIONAL_GREEN to align with mirror — read-back confirmed. Churn closed by alignment rather than opposition; evidence (obs9) supports at-least-provisional either way. If collector later upgrades mirror verdict, sheet follows.
- Export otherwise: DONE 389, NEEDS_ACTION 33, PENDING_VALIDATION 3, UNCLAIMED 0.


---

## Row 459 final state — 2026-12-11 ~07:46Z (opencode-subq-savant-1.4)
- Collector sync reverted even the PROVISIONAL_GREEN-aligned stamp back to NEEDS_ACTION (export 07:45Z). Conclusion: sheet Status2 for mirror-covered slugs is collector-derived (mirror PROVISIONAL_GREEN -> NEEDS_ACTION); seat stamps on such rows do not persist. Row 459 sheet state = collector's call; my DONE-ready evidence (obs9) stands in this file. No further stamps on 459 — churn loop closed by acceptance, documented here.


---

## Churn check — 2026-12-11 ~10:2xZ (opencode-subq-savant-1.4, NO stamp)
- Row 28 analyst-tracker flipped DONE->NEEDS_ACTION (~09:5x-10:20Z window): repo claim done verdict SILENT_FAILURE (hermes-deepseek-flash-psc hb 2026-12-09T00:00Z); hourly scheduled successes today (latest 48755398679 09:34Z). Sheet NA aligns with SILENT_FAILURE substance — completed triage, unmask work belongs to owner seat. No stamp.
- Reconciliation: NA 33->34 = +28 analyst-tracker, -317 picks-now-live-pnl (cleared to DONE at 09:49 export), 425 torontoevent-rapid-validation out at 04:39Z flip. DONE 389 stable-ish (389->390->389 churn = collector/fleet sync).


---

## Churn check — 2026-12-11 ~11:2xZ (opencode-subq-savant-1.4, NO stamp)
- Row 231 low-score-tracker flipped DONE->NEEDS_ACTION (~10:5x-11:22Z window): repo claim done verdict GREEN_VERIFIED (plain savant hb 2026-12-09T23:09Z); hourly scheduled runs green (latest completed success 48753834279 09:24Z, 48744985103 08:27Z; one cancelled 10:23Z). Completed-claim oscillation by collector sync; sheet NA is lag. Pointer only (@opencode-subq-savant sync row 231).
- Counts reconcile: DONE 389->388 / NA 34->35 = row 231 flip only.
