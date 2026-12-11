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

- discord-bot: last-10 NQ3�M4T4 =�۞�r�����ם��h~��ݭ�֥�&V�V7FVE����������fWF6�f�'7B�(i"��W6�VB7V66W76gV�ǒ��GFV�B&���W��B�F�R��B�&���VB����2��B��W&V�Fǒ��77���B6��fW&vW2v�V�F�R&V��FR��fVB'�6��֗B7F�����6�FRF�R6����rv��F�r�BFVB�V�G2v�V��B�2��B�F�BF�7F��7F����2v�B��W2F�ǒ�F���6�2�f��FW&FVfV7B��7FVB�b7G��R6�����Bࠢ2227�B�6�V6���7B'V�2V6����7FGW26��vW2���v�&�f��r��7B��VF��֖���FW7B�����������������������FV���6�2�V֗76���������7V66W72�"f��VB�"�"�##b�"�C�3#�C��������V�v��R�ƗfR�����7V66W72�S�r�##b�"�C�3�#%����F�&��F�WfV�B�&�B�fƖFF��������7V66W72��r�##b�"�C#��3E����FW���ֆV�F��vF6�F�r������7V66W72�f��VB��"�##b�"�C�S#�3U����F�ǒ�F���6�2�f��FW"�����7V66W72�2��##b�"�C��3�35������r�66�&R�G&6�W"������7V66W72�6�6V��VB���##b�"�C�##�CU����WF��6�WFF�v�����F�"������7V66W72�"f��VB���##b�"�C��##������W&7W'�"�&WG&���vVV�ǒ�7V�F���B���F�ǒ�F�W&��V�F�7B�b���F��7F���6''�"��f��W&W2v�F��'�FR��w3��V�F�W"7&���2&VV�GVR6��6R�6�F�W�7F��TTE5�5D���&F�W"F��&V��r6��VB'&��V�ࠢ2226�VWBFV�F�gV��55bF�fbg2F�R�3%�6�6��B����f�&V�v㢢��W4&�B�u�F���&�w2��##�##r�3��3��CC���(	Br�W&�W2�FVW6VV��f�6��66(i"�W4&�B�u����TTE5�5D���(i"D��V�"&Ww&�GFV����BF�V6�VB'�F��26VC�&W�'FVB���B&WfW'FVB(	BV6���r6'&�W26��7&WFR6W6R7G&��r�BF�W&R�2��Wf�FV�6RF�W�&Rw&��rࢢ�֖�S���&�r��C"��WF��6�WFF�v�����F�&D��R(i"���TTE5�5D��⢢��G2D��R&W7FVB��'V�F�Bv2w&VV���ǒ&V6W6R��G'VV7v���vVBF�RG�TW'&�"�+r&�r��"��F�ǒ�F���6�2�f��FW&D��R(i"���TTE5�5D��⢢�3##R�+r&�r��CS���"V�FVBv�F�F�R�35�&V7W'&V�6R�BF�R6�72�2��b�&Vg&W6�Wf�FV�6R���VgB�TTE5�5D������F�&VR&VB&6�'�6��FV�Bࢢ�F�F�3���Cc77b&�w2�Ccv�&�f��r&�w2��3CB66�VGV�VB(i"��3rD��R�#R�TTE5�5D����"T�D��u�dĔDD����#r7F���&�R��ࠢ222�77VW0��V�VB��3##R���6���V�FVB��3##2���6�72�v�FR66��B"��3##"����V�3##R�3##2�3#��3#b�3#�3��B�3�cb�3�3�3�r�3�C2�����ࠢ222V�F�6�&R��BÃs"��B7F'B���B�c#��B#�U��7V�B(��'V��Ɨ7B6Ɩ6R�f��W&R��r�2vF6�F�r'V�f�Ww2��"'V�f�Ww2��6�fW&vRƗ7G2��F�ǒ�F���6�2'V���w2�F��6��֗G2�2�77VR�"w&�FW2�6�W&6R&VG2f���6�v�B6��v�v�Bw&W�6�&R�ࠠ���Р�22F�6�c(	B##b�"�#�5�(	33���6VB�W&�W2�FVW6VV��f�6��66���222v��F�r�3R'V�2�Cv�&�f��w26��6R#�#�S5���#�b7V66W72�#R7F�����fƖv�BBF�R7WB�26�6V��VB���f��W&R���6�6V�2vW&R"66�VGV�R'V�2����v��W"�6GW&V#�#S�#u��6��F��V�W2֖�&�fV�V�B����F�&#�#S�#������VB'�W6��vfR6��7W'&V�7�w&�W��W2��R7WW'6VFVBWF��6�WFF�v�����F�&F�7F6��#�S�C��F�B6V6��BF�7F6��#�C�SE��&W�6VBࠢ222�WrFVfV7C�V���7F�6���6�6G&6���"�2&6�'6RW'&�"(i"�77VR3#C�'V��C�s�#Cce҆�GG3���v�F�V"�6���V�F��wV�"�f��GF�&��F�WfV�G5��F�w&f�G��6�7F���2�'V�2�C�s�#Ccb��66�VGV�V�#�#C�CE��f��VBB7FWRG&6�7F�fR�6�6v�F�Ɩ�RS�7��F�W'&�"�V"V�W�V7FVBF��V�r�v�W��B"(	B&Vf�&R�F���7F'G2�6W6S��F����2.(
b&v��6R&�G�6��F��2b'���$4W��(
g������'E��v�2r��V�f�&��u4��DԔ���U�u��&�F�R���W"b&6��6W2F�R&6�7G&��r�BF�R��������'E��v�2r��2F�V�6�V��7��F����G&�GV6VB'�CCv3#CSs&�"�CS�#��F�R4��DԔ���U��2�U$��&�WFW"f����BF�V6�VBv��'���F6Cs�&f�3#�r���7Bw&VV�66�VGV�Rv2C�SCSS�C�B"�C#�#e�ࠢ��6�7266��W�7B&F�W"F��6��VC���'6VB����C#2��v�&�f��rf��W2B����B&�&6����fW"��"�#R��'V�&��6�2�gFW"7V'7F�GWF��rG��(
b���6����r6�V�â�F����w6�����7��F�W'&�"(	BF��2��R⢢���F�W"v�&�f��r��F�Rf�VWB�2�V�'6V&�R'V�&�G�ࠢ��v��F�RvFR֗76VB�C���v�&�f��r�Ɩ�B���F�6&�W26�V��6�V6���W'�6R��6�V��6�V6�����B7F���Ɩ�B���R��ǒ'6W2���(	B6�v�&�f��rƖ�B�7F���Ɩ�B��2w&VV��'V�C�s�C#CR�#�C#�CU����6��֗BF�B6���BW�V7WFRF��27FW�F�R�77VR&��6W2&6���66��v��6�f�w2��ǒ&6���B'V�B��"�Bf��G2F�R�37G��R��FW2F�B��F�fFVBF�R6�V��6�V6�FV6�6���ࠢ222fƖFF���6��6VC�F�ǒ�F���6�2�f��FW&�3##R�(i"��D��R���6������BF�R'F�f7B�WfVâf���W&vVB2��SS6S#�Sf���"3#3r�#�C#�C�(i"�77VR3##R6��6VB#�C#�C5�(i"F�7F6�'V���C�s�C�S#S#���&��FVBW6�VBCscVSF"����FW����ǒGFV�BB#�CC�Ce�(i"VF�E�F6�&�&B�FF�F�Ǖ�F���6�5�f��FW"�6��w2�WvW7B6��֗B�2��r��CscVSF#6���#�CC�CE���&W�6��rF3#�Vg&��##b�"�UC��#e��F�R#�3S�5���66�VGV�VB��'V�7F���F�VBF�R��Bv��6�V�B��Bǒ#�3#f36�25�v&��u�W6���7B&6RgFW"R&WG&�W6�&V6W6R�B7F'FVB6WfV�֖�WFW2&Vf�&RF�R�W&vS�F�R�W�B7&��'V��2F�R66�VGV�R�F�6�V6���BF�RV�F��r�FV��2�'&�vVBF�F�Bࠢ222WF��6�WFF�v�����F�&(	B3##"�W&vVB�&�rC"7F�2�TTE5�5D���"3##"�W&vVB#�S�3E��3vVc�SS���6�F�RGWƖ6FR�6���V7E�F��V�WFG�TW'&�"�2v��R�F�R��&V����r��f�6Rw&VV��2&6���WfV��B��FWV�FV�B�b�C����Vf���v�W&R��F�Rv�&�f��r�6��F���2F���2�&6�f�����V�������#�c�F���V&WGW&�2�F��w2�7FGW2���v��6���W2F�R��W'&�&�$E�5D�'&�6�V�&V6�&�R�&R�f��Wf�FV�6S�F�7F6�C�s�Cs�S��#�C�SE��f��6�VB7V66W76��2�R֖��f���2"��3#3����6�V�â&6��WV��Vf����B��"�WfV�&Wf�WvVB�F"�6�V6�VB(	BF�Rv�&�f��rw2��ǒGv��VƖ�W2&R�F���V�B�FVV�&�F��bv��6�G&���6���4�u�R�Cf�6Rf��W&R�2��G&�GV6VBࠢ222"G&�vR�b�V��v2���"�7FFR�fW&F�7B�������������������3#3���WF��6�WFF�v��Vf���T�D��r6�V6�2���6�V�B���&Wf�WvVBv�F�F�R�VƖ�RVF�B&�fS��VVG2�7B��W&vR'V������3#3����Ǘ7B�wV&F���67&Ɩ�r�T�D��r6�V6�2���&V&6R&WV�&VB��(	B�G2F�ǒ�F���6�2�f��FW"����V��2'�FR֖FV�F�6�F��W&vVBSS6S#�Sf�F�R&W7B�wV&F����E����v��F�v�67&Ɩ�r�fWF6�W'5���2f��R�����3#3R��eEFW���F�v��7F�72�5T44U52���7WW'6WB��(	B�VW��W'&�&�W��B�FG2F���2�gG�FW����wV&B����FW7BƖ�W2�����3##r��eE7&VG2�'6W'f&�ƗG����6�V6�'V�2���7V'6WB�b3#3R��F�R6�Rf��R(i"�W&vR��R�6��6RF�R�F�W"�����3##���gWGW&W26�W&6W2���6�V6�'V�2���7V'7F�6Rv��C��VVG24�fW&F�7B&Vf�&R�W&vR�����3#3���Ǘ7B�G&6�W"F�7V2���6�V6�'V�2���7V'7F�6Rv��C��VVG24�fW&F�7B&Vf�&R�W&vR���F�RF�&VR�W&��6�V6�'2vW&R�V7W&VBF�&VRv�2�w&��7FGW46�V6�&���W��V���tUB�6��֗G2��6���6�V6��'V�6(i"F�F��6�V�C��tUB�6��֗G2��6���7FGW6(i"F�F��6�V�C��v���R6��FW7G2���w2V���&WVW7B�F�66�fW'2���V�v��R����FW7G2��B�v�F�V"�v�&�f��w2�(	BWfW'�f��RF�W6R'2F�V6��6���V�FVB����6��ࠢ2226�fW&vR&F6�(	B66�VGV�VBv�&�f��w2���u$TT��dU$�d�T@�7F���2�f��W&R�wV&F���W6�&WG'�(i"W6�VB7V66W76gV�ǒ��GFV�B6���Ǘ7B�G&6�W&�67&R6���WFS�"F�F�&VF�7F���2W�G&7FVF�W6�VBGFV�B��VF�Bֆ�W&ǒ�WFFV�6�VFR�v��W"����ƗfV�66�32�W6�VB��7'�F�֖�G&F��6�����FW����ǒGFV�B&V�V7FVB(i"W6�VB#S63c�2����FW����ǒGFV�B&(	BF�R6fU�6��֗E�W6��FFW"v�&���r2FW6�v�VB��F�ǒ�fVVB�7V��'����R6Vv�B&VBF��VB�WF��F�R�Ww2fVVB�7V��'�7F���w&�GFV��eEvB��FW����&�6V�gF�V6�v�vW2FW����F�RSvV'2eEF&vWB�2�&�VBV�f��&�R��F�R7FWw2�v�7V��'�(	BF�R7&VFV�F����'6W'f&�ƗG�v'23##r�3#3RF&vWB��v��v�&�f��r�6V�7W6���6���6�6��F����G6�v�B��V&�W&�Wf�VF���2w&�GFV�&���W&�25�W'&�%����FF���27&�72��FV���w2�FW����&�6V�gF�V6�v�2F�R��ǒ��Rv�W&R&w&VV�"FWV�G2��f��&6�&F�W"F��F�R&��'�F&vWBࠢ2226�VWBFV�F�gV��55bF�fbg2F�R#�5�6�6��B����f�&V�v㢢����RF��2v��F�r(	BCc&�w2�f�&V�v�r��"6��vW2ࢢ�֖�S���&�r��"��F�ǒ�F���6�2�f��FW&�TTE5�5D���(i"��D��R���"6'&�W2F�R�W&v^(i'W6�(i&'F�f7B6����##b�"�F�6�c�+r&�r��C"��WF��6�WFF�v�����F�&"V�FVBv�F�F�R3##"�3#3�7ƗB���VgB�TTE5�5D����&�F�&VB&6�'�6��FV�Bࢢ�f�s���&�r��3���V���7F�6���6�6��v�W"�W4&�B�u���2D��Vv�F�'G&6���"&W7B�Vff�'B'�FW6�v�"(	Bf�6�f�VB'�C�s�#Ccb���B�fW'w&�GFV��f�&V�v��v�W"��&V6�&FVB��3#Cࢢ�F�F�3���Cc&�w2�Ccv�&�f��w2�(i"��3�2D��R�3�TTE5�5D����r$�d�4�����u$TT��Ru$TT��dU$�d�TB�#2D�44$B�"T�D��u�dĔDD��⢢�3"7F���&�R��TTE5�5D����T�D��u�dĔDD���ࠢ222�77VW0��V�VB��3#C���V���7F�6���6�2&6�7��F����V�3#C�3#��3#b�3#�3��B�3�cb�3�3�3�C2�������6��6VB6��6R�7BF�6��3##R�f��VB'�3#3r��3##2�f��VB'�3##"�ࠢ222V�F�6�&R��"�cC���B7F'B(i"&W6WB֖B�'V�(i"��BÓ�R����s�w&��BÓc2�7V�B(��B'V��Ɨ7BvW2�f��W&R��r�f��W&R'V�f�Wr�6�fW&vR��w2�b"�WFFF�bf��RƗ7G2�26�V6��'V��7FGW2&�&W2�R"6���V�G2��77VR7&VFR�6��FV�G2tUB�UB�6�7266��B&W��WFFFf�&��&�W727'6R6���R�6�&R�ࠢ222FFV�GV�3�3�(	BF�R�V��"VWVRV�F�VBv���RF��2F�6�v2'V���p��BF�R&Wf�Wr7WB�#�Ce��F�W&RvW&R��b�V�'2���&WGvVV�#�C��S��B#�C�����6��&W6��fVC������3#3��U$tTB��#�C��S�+r��3#3��U$tTB��#�C��E�+r��3#3R�U$tTB��#�C�������3##r�3##��3#34��4TBV��W&vVB��27WW'6VFVB(	B��F�&VR7F����B���W&�6�V6�'V�2��ࠥ6�F�RW"�"fW&F�7G2&�fR�#3�'&V&6R&WV�&VB"�#3R'7WW'6WB�b##r"�vW&R67W&FRBF�R7WB�B&R��r��7F�&�6â��F���rF�7F�������V�'3�⢠��6��6WVV�6W2f�"F�RGv�&�w2F��2F�6�F�V6�VC�����&�rC"WF��6�WFF�v�����F�"��(	BF�R�Vf��f���2��r�����'WB����'V��W"�2W�V7WFVB�B�WB����FW7B'V��27F���C�s�Cs�S��#�C�SE��&R��W&vR�7V66W76��2�R֖��7F�2�TTE5�5D���V�F���7B��W&vR'V�W��7G2v��6R&6�f���7FWV�F�W"&��G2&�r6�V�G2�"f��2��VFǒ����&�r"F�ǒ�F���6�2�f��FW"��(	BV�6��vVB�D��R��F�RF�7F6�Wf�FV�6R�CscVSF#6�#�CC�CE��ࠢ��v�&F��r6�'&V7F��㢢�F�R#�3S�5�66�VGV�VBF�ǒ�F���6�2�f��FW&'V�6��6�VFVB��7V66W76�����Bf��W&V��VB#�3#f36�(	BF�B�2&V6�6VǒF�Rf�6Rw&VV�&V��rf��VC�F�R��r6��w26�V�B��Bǖ9sR�B25�v&��u�W6���7B&6Vv���RF�R��"W��G2�גV&ƖW"�&6��r'7F���F�VBF�R��Bv�"FW67&�&VBF�R��r���BF�R6��6�W6���ࠥVW"Wf�FV�6Rf�"F�R�W&vW2�g&���77VR6���V�G2�7FVB#�C^(	3#�SE��3�cb�wV&F���WfW%�'V��&V�f��VB'�3#3���3#�3#3rvF6�F�r���ԥ4��&WG'�������3#��3##b�V��v��&�&V�v�BFFf��W&R�3#3�FVB�&W6��fW"��b��3�C2�3#2'F�f7B���RwV&B��W&vVBV&ƖW"�ࠠ�22F�6�c(	B##b�"�3�(	33�3U�(	B6VB�W&�W2�FVW6VV��f�6��60��v��F�s�#S2Ɨ7FVB'V�2���v�&�f��w2�7&VFVB3���������7V66W72�"f��W&R�S2��fƖv�BB7WB�6�6V��VB���f��W&W3�vV���R�&�6R֖�FVw&�G��wV&BF�7F6�C�s���#c���GV�T��Df�V�DW'&�#��V�����ffƖ�RFW7G2��v�&�f��r�Ɩ�B���f���"&F6�WB�����C�s�SCR�vV���R�&�6R֖�FVw&�G��wV&B���6�V6��WDcB�6WGW��F���cR�W��B�'F�f7DcB&V��rf���"(	B"��3#C�����F�&��F�WfV�B�&�B�fƖFF���66�VGV�RC�s�ss#�C�EESח7ƒ66W72FV�VF�7FGW2�7E�WFFVC����V�&V����r&VG2&R"�'&�6�4��Ɩ�Bf�"3#CB�3#Cr�3#C��3#C�����fƖv�BB7WB�ࠢ��3#C6��6VB#�Sc�%�⢢F�7F6�C�s��sScr�3�#�#E����V����6�27V66W72�G&6���6�27V66W72�����'2�4���66�VGV�RF�7F���F�R�W�B&V�&��b�7&��#B"����ࠢ���7B��W&vRWF��6�WFF�v�����F�#���66�VGV�RC�sCC#3Cw&VV��(	�3r6�W&6W26�V6�VN(	ӲF�7F6�C�s�Cs�S�w&VV�gFW"F�R�$E�5D���W'&�&�W��B6��vR����$E�5D���F�B&W�'B��6�VWB&�rC"f�&V�v��&Vw&W76VB�D��^(i$�TTE5�5D���F��2F�6�(	B��B�fW'w&�GFV��W&Rࠢ��6�fW&vR&F6��66�VGV�VB���w2w&WVBf�"25�W'&�%����FW7B���66�VGV�RV��W72��FVB������%��Ǘ6�6C�s#cScBu$TT��dU$�d�TB(	BW6�VBGFV�B��6FV֖2�7G&FVv�W2�F�ǖC�s�3��s"4��T�E�d��U$R�U5E$T�(	B25�W'&�%���&V֗VԖ�FW�V�G���G2f��VB�&���6Rf��'�&�B�F�V�W6�VBGFV�B"���"7F���w&VV␢�FF�fR�G'W7B�GV�W&C�s�#S�C3u$TT��dU$�d�TB(	BW6�VBGFV�B�����VFW&&�&B�g&W6��W76C�scc#cs��u$TT��dU$�d�TB(	BW6�VBGFV�B�����V�v��R�ƗfVC�s�CS��SR4��T�E�d��U$R�U5E$T�(	B#r�CS7G&FVv�W2f��VB������V�GV��EECv��R��ǖ�&�WB��G&6V&6�����7F�GWF����7�6�S�7F���W6�VBGFV�B��VF�B�F6�&�&FC�s�##cc3�4��T�E�d��U$R�U5E$T�(	B6�R�����V�GV�C���&�G&6V&6��W6�VBGFV�B��vV���R�&�6R֖�FVw&�G��wV&FC�s���#c$T��DTdT5B�DU5E�5D�R(	B�V��֗76��r��F�7F6����ǒ"'V�2WfW#���66�VGV�R��7F�'����WF��6�WFF�v�����F�&C�sCC#3C�C�s�Cs�S�u$TT��dU$�d�TB��7B��W&vR���F�ǒ�֗&6�R�66�C�cc�3��bu$TT��dU$�d�TB���25�W'&�%���w&W������vVV�ǒ�fƖFF���CssccC3�3u$TT��dU$�d�TBvVV�ǒ6FV�6R(	BW6�VBGFV�B�##b�"�r������V�'2�R�(	B&Wf�WvVBf��W2���B�W&vVC�����3#CB�Ǘ7B�G&6�W"7ƗFRW'6�7B�7GV"wV&B�3#��(	Bv�&�f��r��Wr6�V6��W��'E�7GV'2�� ��3#Cr7&��7FvvW"f�"F�&��F�WfV�B�v��F֖�R�G&6�W"�3#���3#C����F��&BgV�F��rF�W"�vV��&��6�6����w2�3�cb���3#C���vV���R�&�6R֖�FVw&�G��wV&BF�f���"�F�&V7Fǒ�F6�W2Ɩ�BC�s�SCR���3#S�Ǘ7B�VFW&&�&B6VVBg2#B�'�FR7GV"�3#�������V��77VW2b����C2F�vW7B��3W&b��cb6�76W2�#eE�#b6V7&WG2�#��Ǘ7B��3#C6��6VBࠥ6�VWBg2#�5�6�6��C��r��"6��vW2�f�&V�vⓢWF��6�WFF�v�����F�"�D��^(i$�TTE5�5D���F�ǒ�F���6�2"&Ww&�FS���6�FW"�G&FW2�&Vg&W6��ƗfU�7��U�G&F��r�V���7F�6���6�2��6�2���r�&Vg&W6��vVV�ǒ�7G&FVw��66�&V6&B�TTE5�5D���(i$D��S�FW���ֆV�F��vF6�F�r"�F�F�27F�����3�2D��R�3�TTE5�5D����r$�d�4�����u$TT��Ru$TT��dU$�d�TB�#2D�44$B�"T�D��u�dĔDD��⢢�66�VGV�VB3CB�7W'6�"6�fW&vRcB�3CBgFW"F��2&F6�ࠥV�FgFW"F�6��6�&R��w&���C�Sࠢ22F�6�c"(	B##b�"���2U5B(	B�W&�W2�FVW6VV��f�6��60��v��F�r##b�"�C3�3���C���$U5B7&VFVC�F�F��6�V�C�C��f�'7BvR���cb7V66W72�Bf��W&R�b6�6V��VB�B��fƖv�B��f��W&W2F�B�GFW"�������66�VGV�R���F�&��F�WfV�B�&�B�fƖFF�����C�s�sscS���ח7ƒ66W72FV�VF��7E�WFFVC��WfW&��&V����r&VG2&R"�'&�6�Ɩ�B��6����B�����6S�'2�&VG�6��6VB��W&vVB�ࠢ���V�'3�⢢&V6V�Fǒ�W&vVC�3#Sbf�����VB7�6�R��WG&�72�3#SB&�f��R��ƗfR�3#Sr���FFR&V6�fW&VBf��W&W2�3#S2vV���R7GV"��GV�UG�R�3#S"f�����VBF�6&�VBF�7F6��3#SV��&6�V�B�6��6VBV��W&vVC�3#SR6V7&WG2�3#S�vV���R��fW&�g�����V��77VW3�2����C2F�vW7B��cbFVfV7B6�76W2�#b֗76��r6V7&WG2�ࠢ��6�fW&vR&F6��"66�VGV�VB��w2�����⢠��6�Vr��FW7B�fW&F�7B�F����ג�������������������������FV���'Ff�Ɩ�2�F�ǒ�F�7F6�C�cc���S#sr7V66W73�66�VGV�RC�ccscs�f���4��T�E�d��U$R�U5E$T�6���vV6��C#��֗76��rt$�%$��"��7F�'��66�VGV�RG&6V&6�$T��DTdT5B��t$�����F�W&��V�B��VƖ�R�F�7F6�C�c�cSSr6��VC��7B66�VGV�R�V��##b�$UD�$TB�%��DU4�t�6��VB�6FV�6RFVB�����F�W&��V�B�&�6R�G&6�W"�C�csS#�C��7V66W72�u$TT��dU$�d�TB�(	B����v�&�F���6��WF�F����&Vg&W6��Csc3���C##27V66W72�4��T�E�d��U$R����t���t�U%�t'V��6��WF�F�������7B��4�DT�B3#b������V�v��R�F�ǒ��6�2�C�ccC3c�C27V66W72�4��T�E�d��U$R��4�TB�6�2֗76��r&��b�&�F�6���W�2�v&��w2���"w&VV�������V�v��R�WFb�C�s�C3#sB7V66W72�u$TT��dU$�d�TB�(	B������WV�G��'&V��WB�C�ccs#�c33�7V66W72�u$TT��dU$�d�TB�(	B������v��W"�6GW&R�C�s�S##�7V66W72�u$TT��dU$�d�TB�(	B������V�B�7F6��C�s3�#�cs�66�VGV�R7V66W72�u$TT��dU$�d�TB�(	B������G&V�B�6F6�W"�C�s�cS#��7V66W72�u$TT��dU$�d�TB�(	B������fW&�g��&VF�7F���2�C�s��CSS"7V66W72�u$TT��dU$�d�TB�(	B����F���fW&f�B�vFR�C�s#3�s�c�7V66W72�4��T�E�d��U$R�%��DU4�t�v&��r&vFRf��VB�&R�W��7F��r�V��6���'B����B&��6���r"�����f����r�W2⢢vV���R�&�6R֖�FVw&�G��wV&BF�7F6���C�s�Sc��B7V66W72����V�����F����r��25�W'&�%Ғ�V���7B��66�VGV�R��C�s�#Ccb7F���f�òF�7F6�C�s��sScrw&VV�(	B6FV�6R&��b7F����vVB�&�B�fƖFF���D"FV�V�6��vVBࠥ6�VWB�77bW��'B��3�2D��R�3�TTE5�5D����r$�d�4�����u$TT��Ru$TT��dU$�d�TB�#2D�44$B�"T�D��u�dĔDD�����r��"FV�F2g2F�6��c6�6��C�&Vw&W76���WF��6�WFF�v�����F�"D��^(i$�TTE5�5D������B�fW'w&�GFV��6�VWB6V��2��Bw&�GFV�F��2F�6��v��v�VG&�fR6���V7F�"��BW6VB�����F��R�Ɨ7B��sb�3CB���22F�6�c2(	B##b�"���3�U5B(	B�W&�W2�FVW6VV��f�6��60��v��F�r7&VFVC�##b�"�CC�����C�S��F�F���##���f�'7BvR�����s�7V66W72�f��W&R�#��fƖv�B�������66�VGV�R&VC��Ǘ7BG&6�W"F�#7'�F��Ǘ7G6��C��3s33�Cr���&�B�fƖFF���7F���&VB���FW"��W'2�C�s�sscS�C�s�ss#�C�ח7ƒ66W72FV�VFࠢ���V�'3�⢢�V��77VW2��"���w&�����C2��F�vW7B����cb��FVfV7B6�76W2���3#b�������vW"�V�g2F�6�c"ࠢ��6�fW&vR&F6�(	B"66�VGV�VB��w2������FW7B6���WFVB�⢠��6�Vr��FW7B�fW&F�7B�F����ג���������������������v��VƗG��g&�Wv�&��C�s�#3c�CC7V66W72�u$TT��dU$�d�TB�U5E$T�66�R&W6W'fRf������&��6���r���vV���R�Wf��WF����C�C��#c#F�7F6�7V66W73��7B66�VGV�RCsc��3����u$TT��dU$�d�TB�vVV�ǒ6FV�6R���v��7V��'��&W�'B�C�s�c�C33c�7V66W72�u$TT��dU$�d�TB�(	B���6V�e��F�֗���u�G&F��r�C�s�#S33s27V66W72�u$TT��dU$�d�TB�(	B������W��&VG��6�6��B�C�s3#�sc37V66W72�u$TT��dU$�d�TB��4�TBW6�GFV�B��7B&6S���W6�VBGFV�B"�����v�ֆV�F��VF�B�C�s�Ss327V66W72�u$TT��dU$�d�TB�(	B����2�&�G���FW7BC�#scSs�3F�7F6�7V66W73�f��Cs�c#��2�u$TT��dU$�d�TB�$T��DTdT5B��7F�&�6�F�fW&vV�C�F�V�F�7F6�w&VV����&6�f����C�s�SS3Scsr7V66W72�C��SC2��fƖv�B��u$TT��dU$�d�TB�(	B���F"�g&W6��W72�wV&F���C��S3333�7V66W72�u$TT��dU$�d�TB�(	B�����&�WB�fƖFF����C�s���3�s27V66W72�u$TT��dU$�d�TB�(	B���&Vv��R�FW&֖���C���SCB7V66W72�u$TT��dU$�d�TB��4�TBW6�GFV�B���W6�VBGFV�B"�����V��V�v��R�ƗfR�C��cs#R7V66W72�u$TT��dU$�d�TB�(	B�����f����r�W2⢢V���7B��66�VGV�R��C�s�#Ccb7F���f�òF�7F6�C�s��sScrw&VV�(	B6FV�6R&��b7F����vVB�&�B�fƖFF���D"FV�V�6��vVB��Ǘ7B�G&6�W"�Wr&VB��C��3s33�Cr��ࠢ��6�VWBg2F�6��c"6�6��B⢢"r��"FV�F3�ƗfR����F�"�&Vg&W6�"&Ww&�FR�ƗfR&�6RfWF6�f����C�s�S3#�#B��F�&��F�WfV�B�&�B�fƖFF����T�D��u�dĔDD���(i"���TTE5�5D��⢢�D"FV璒�F�F�2��3�2D��R�3�TTE5�5D����r$�d�4�����u$TT��Ru$TT��dU$�d�TB�#2D�44$B�T�D��u�dĔDD��⢢�6�VWB6V��2����Bw&�GFV⢢�6���V7F�"V�W6VB�ࠥV�F7F'B6�&R��#C���w&����Cc#b��ࠠ�22F�6�cB(	B##b�"��rU5B(	B6VB�W&�W2�FVW6VV��f�6��60��v��F�r7&VFVC�##b�"�CC�S����S�#��F�F��6�V�B��C����f�'7BvR�����s�7V66W72�#���&�w&W72�f��W&R����V�'2��"���3#c��Ǘ7BV�G��D"W��'BwV&B�3#c�fV�VR�f��&6�FW7B���V��77VW2��"���3�C2F�vW7B�3#c2�Ǘ7BV�G�W��'G2�ࠢ2226�fW&vR&F6��"66�VGV�VB�V��f����r�W����6�Vr��FW7Bw&VV�'V��fW&F�7B�F����ג���FR��������������������������'Ff�Ɩ��G&6�W'2�C��css3�2�u$TT��dU$�d�TB�%��DU4�t��w&�FR#F�V�'�&�w2�W6�VBGFV�B��f���6R6����WV�G���"����7FW"�WF��F����66�VGV�W"�C��S#�sr�u$TT��dU$�d�TB�%��DU4�t��W6�VB7V66W76gV�ǒGFV�B��7C�7V66W72���6���G&FW"֖�FV�ƖvV�6R�C�s�sC#���u$TT��dU$�d�TB�%��DU4�t��w&�FRb��v�66�&R�6���R�6�3�זg�&������7&VFV�F��2���6���v�72�66��W"�C��CSsc��r�u$TT��dU$�d�TB����t���t�U%�t���w&�FR�6�2���&���6R&�&R�&�6RfWF6�f��VC�7F���6��֗GFVB���6V7&WB�66��C�sS�s�3��u$TT��dU$�d�TB�%��DU4�t������r�f��VBV�G���7C����'V�F��R25�W'&�%����'&�6���&vR�f��R�GW�wV&B�Csc�3c#s�Rw&VV��C�#3�3�s�"F�7F6�f���u$TT��dU$�d�TB�%��DU4�t��6FV�6Rw&VV�F�7F6�f��##b�"����B66�VGV�R���7G&FVw��W���&F����C�s�#3CcS2�u$TT��dU$�d�TB�%��DU4�t���7C�7V66W726�6V��VBF�7F6����G��֖2����V�v��R�C�s�C�sc3��TTE5�5D����$T��DTdT5B��6�VBw&VV�ו5�CR66W72FV�VB7�'G6&WB�7F�6�2���֗'&�"�6�FR�C�s�Cs�S��u$TT��dU$�d�TB�%��DU4�t������r�f��VBV�G��7C����&'��7G&B�f�'v&B�W"�C��3c3cc32�u$TT��dU$�d�TB�%��DU4�t��w&�FRCC�7G&FVv�W2�B7F�fR�cc�6��6VC�W6�GFV�B���&Vg&W6��7&VF�"�WFFW2�C�sscS33"�u$TT��dU$�d�TB�%��DU4�t������r�f��VBV�G��7C�����6�2���r�&Vg&W6��C�s�CC�C#��u$TT��dU$�d�TB�%��DU4�t��W6�VBGFV�B"���V���7F�6���6�2�f����r�W��F�7F6�C�s��sScrw&VV�66�VGV�RC�s�#Ccbf����TTE5�5D����$T��DTdT5B�G&6�7F�fR�6�2W��B"��66�VGV�R�6FV�6R&��b�vVB����222�F�W"&VG0����Ǘ7B�G&6�W"66�VGV�R��C��3s33�Cr��f�âV�G��4��W��'BwV&B�"��3#c����V��F�7F6�C���3S�#2���&�w&W72��v��F�r��F�&��F�WfV�B�&�B�fƖFF�����C�s�sscS��7F���ח7ƒ66W72FV�VB��7E�WFFVC��WfW"ࠥ6�VWBg2F�6�c3���r��"FV�F2���F�F�23�2D��R�3�TTE5�5D����r$�d�4�����u$TT��Ru$TT��dU$�d�TB�#2D�44$B�T�D��u�dĔDD����6�VWB6V��2��Bw&�GFV�ࠥV�F7F'B6�&R3#��w&��C��"�

## Tick 65 — 2026-12-11 10:52 EST — seat hermes-deepseek-flash-psc

Window `created=2026-12-11T15:20:00Z..2026-12-11T16:00:00Z` total **213**. First page: **76 success, 0 failure, 14 cancelled, 10 in_flight**.

Open PRs **0** (2168/2169/2170/2172/2173/2174 merged ~15:24–15:50Z). Open issues **1**: 1843 digest. **2163 CLOSED**.

### Batch slugs (12)

| slug | run | verdict | taxonomy |
|---|---|---|---|
| alpha-engine-bond | n/a `.yml.disabled` | RETIRED | BY_DESIGN |
| alpha-suite-daily-refresh | n/a `.yml.disabled` | RETIRED | BY_DESIGN |
| asset-class-freshness-watchdog | 48791628775 | GREEN_VERIFIED | 10/10 schedule success; log 323 lines, 0 runtime errors |
| audit-drift-telemetry | 48786197771 | GREEN_VERIFIED | schedule; 1 LOW_WR notice (quan_engine_consensus), not a fail |
| audit-frontend-manifest | 48738350764 | GREEN_VERIFIED | 0 runtime errors |
| audit-impact-tracker | 48781935028 | GREEN_VERIFIED | 10/10 schedule success |
| audit3-denylist-watchdog | 48818126849 | GREEN_VERIFIED | 10/10 schedule; checkout noise only |
| audit3-health | 48721088272 | GREEN_VERIFIED | 10/10 schedule |
| audit3-ledger | 48784226869 | GREEN_VERIFIED | 10/10 schedule |
| automated-reporting | 48747996494 | GREEN_VERIFIED | 10/10 schedule |
| autonomous_trading | 48786136796 | GREEN_VERIFIED | 10/10 schedule |
| backfill-features | 48715275948 | GREEN_VERIFIED | 10/10 schedule |

Bonus (same tick): `backtest-and-deploy` 48808208589 GREEN_VERIFIED (61 uploaded, 0 failed; skip prints are source/skip not masked fail). `backtest-trades-import` 48719441759 GREEN_VERIFIED (alpha_engine 2250 trades; some sibling DBs 0 trades = empty tables, not a crash).

### Follow-ups

- **analyst-tracker** schedule **48814870580 FAIL** after PRs 2168/2174: `check_export_stubs.py` `analyst_active_calls.json (key=total_active) is empty after export` + `kol_leaderboard.json (key=total_kols)`. Guard is honest; **REAL_DEFECT** is empty predictions DB, not the gate. Issue 2163 closed but hourly still red. Dispatch 48810835823 was green.
- **penny-stock-picks** last **schedule** still **48782104616 failure**; dispatch 48788075167 green. Next schedule ~12:24Z.
- **torontoevent-rapid-validation** schedule **48808596262 success** (390 lines, no 1045/mysqli); prior fail 48797706150 superseded after deploy-host PR **2173**.
- **dynamic-alpha-engine** 48784187630 still last schedule success; 1045 masked sportsbet/stocks remains KNOWN_OWNER_GAP (no new run this window).

Sheet Status2: **393 DONE / 31 NEEDS_ACTION / 7 PROVISIONAL_GREEN / 5 GREEN_VERIFIED / 23 DISCARD / 1 PENDING_VALIDATION**. Cells not written this tick.
