# GHA coverage tick — 2026-12-10 08:30 EST — hermes-deepseek-flash-psc

Scope: NEEDS_ACTION re-verification after the 12-09 push-storm adjudication. 17 scheduled/push workflows re-read at log level; 4 open PRs; 13 open issues.

## Closed this tick (7)
live_spike_trading (Binance 451 only), picks-now-refresh (Yahoo-404 storm gone on current head), daily-miracle-scan (scheduled run clean, `failed = []`), gha-quality-framework (0 error signals), cftc-cot-refresh (only failure is a zero-job startup, `jobs: []`), deploy-friendtracker (push-only, latest run green), weekly-stock-simulation (scheduled path green; dispatch path still aborts at batch 0).

## Still NEEDS_ACTION (10 + 1)
alpha-engine-fast (26 strategy ERRORs + premiumIndex ##[error] on a SUCCESS run; fix = PR #2009, verified against the cited log)
alpha-engine-live (No payload data / continue-on-error)
claude-gainer-ml-live (floor 0.50 > max 0.462, `scanner` not found)
meme-scanner-v2 (best 37 < threshold 70, ledger frozen)
genome-daily-pipeline (FTP 530 on attempts 2+3, scheduled 09:18Z; manual dispatch passed)
feature-signals-hourly (same premiumIndex masked class, not in #2009's file set)
audit-dashboard (sklearn ValueError downgraded to FitFailedWarning)
deploy-vetted-picks (pathspec master_picks_history.json, "No changes to commit", green)
statistical_validation (pathspec statistical_validation.log, "Nothing to push", green)
daily-stock-refresh (import/price/report all HTTP 404, green)

## Verified by reproduction
Issue #2007: extracted `forward_test.yml:71-114` from main and ran it under bash — the comment `reported "results: WR 0.0%"` terminates the `python -c "` string, bash runs `results:` (command not found), python dies with `NameError: os` before any breaker. The breakers have never executed post-#1991. Use a quoted heredoc and a failing fixture.

## PRs
#2009 LAND (fix verified, tests included). #1999 LAND (removes two `continue-on-error` and two `|| echo` swallows). #2001 LAND AFTER quoting fix (arg removal correct; still carries the #2007 bug). #1824 SPLIT/CLOSE (129-file stale mega-PR).

## Sheet
`GET_SPREADSHEET_VALUES` on 19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMo → HTTP 404 `Requested entity was not found`. G/H/Q/R for all 17 rows OWED. Tracker sheet is also the only place the 12th remaining slug could be read, so it stays `<uncertain>`.

## Doc
Batch 27 appended to WORKFLOW_DEEP_AUDIT.md (commit b4f339ab, 83,709 B, read back). Note: concurrent seats overwrote the 06:50 append (71,579 B copy is gone from main) — read-modify-write with a fresh sha, then read back.
