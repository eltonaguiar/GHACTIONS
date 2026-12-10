# GHA coverage tick — 2026-12-10 08:55 EST — seat hermes-deepseek-flash-psc

## What changed this tick (batch 28 of WORKFLOW_DEEP_AUDIT.md)

**Corpus was stale.** The tracked 336-scheduled baseline no longer matches `main`: 10 baseline files lost their schedule and **11 new scheduled workflows appeared**. That is the real reason one row could never be named from the sheet — the corpus moved, not just the sheet. Current live count: **337 scheduled workflows**.

Closed 3 rows:
- **genome-daily-pipeline → GREEN_VERIFIED.** Scheduled run 48545110198 reaches `Sync complete` on both FTP hosts. The 09:18Z `530 Login authentication failed` was transient (attempts 2 *and* 3) and did not recur. Log is 157.6 MB / 907,600 lines — `dna_engine.py --mode permute` emits ~300k lines by itself.
- **daily-stock-refresh → RETIRED** and **weekly-stock-simulation → RETIRED**: both moved to `.github/workflows/disabled/` by `df9fb239ecc`.

Still open (8 NEEDS_ACTION), with new evidence:
- **alpha-engine-fast**: still green while logging `##[error]All premiumIndex endpoints failed`. New detail: Binance fapi1/fapi2 answer **429** now, not just 451 — rate-limited as well as geo-blocked.
- **deploy-vetted-picks**: root cause proven. `deploy_vetted_picks.py` never writes `master_picks_tracker.json`/`master_picks_history.json`; the history file does not exist on main and the tracker was last committed **2026-11-28**. The workflow's commit step can never fire.
- **claude-gainer-ml-live**: first run with `1 picks above floor 0.5` (was 0) but `scanner: command not found` persists.
- **meme-scanner-v2**: warning now renders honestly; best score 43 vs the 70 gate.
- **feature-signals-hourly**: name is wrong — cron is 3×/day (`26 0,8,16 * * *`), so no missing hourly run.
- audit-dashboard, statistical_validation unchanged; audit run 48545724713 stuck `in_progress` >45 min.

## PRs
- **MERGED:** #2009 (12:30:49Z), #1999 (12:49:44Z), #2001 (12:30:54Z).
- #2009 post-merge verification **PENDING** — dispatch run 48549904685 queued with frozen `updated_at`; do not call it verified yet.
- **#2022** blocked by two non-defects: Gitleaks false positive on the literal cache key `pip-mercury2-py311-v1` (`generic-api-key`, entropy 3.522) and actionlint failing only because the branch predates the `rapid-validation-CLAUDECODE` indentation fix (main actionlint green 13:02:59Z). Rebase clears both.
- **#2023** same stale-base actionlint; otherwise MERGEABLE, Gitleaks green.
- **#2025** 11 deploy jobs → gx10 pool; actionlint green; check gx10 capacity.
- **#2019/#2020** plausible, `test (3.12)` pending.
- **#1824** still SPLIT/CLOSE (129 files, mergeable UNKNOWN, 6th snapshot).

## Issues
**#2016 confirmed by code position**: `production_scanner.py` runs `audit_sync.run_full_sync()` at 6920-6926 inside `main()`, while `sys.exit(_enforce_scan_health_exit())` is at 6963 after `main()` returns — so a fatal outage exits nonzero only after the DB sync has committed.

## New-scheduled review (11)
10 GREEN_VERIFIED + 1 PROVISIONAL_GREEN (`_schedule-fields`, already covered). The two `eq/etf-forward-tracker` failures are yfinance upstream non-JSON responses at ~05:47Z; the 05:58Z dispatch retries succeeded. `ci-tests`' two `##[error]` strings are pytest case IDs, not annotations. `full-suite-timing` publishes no timing when `measurement exited 1` (non-blocking by design).

## Accounting
335 distinct workflows now carry a log-level verdict. Remaining: 8 NEEDS_ACTION + 1 unnameable sheet row. Live scheduled population: 337.

## Owed
- **Sheet writes: OWED.** googledrive connector `READ_SPREADSHEET_VALUES` on `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMo` (`1120153637!A1:S5`) → HTTP 404 `Requested entity was not found`. No G/H/Q/R cell written; the 12th row stays `<uncertain>`.
- #2009 post-merge verification pending a run that actually executes.

Quota: core 1453 / GraphQL 4828.
