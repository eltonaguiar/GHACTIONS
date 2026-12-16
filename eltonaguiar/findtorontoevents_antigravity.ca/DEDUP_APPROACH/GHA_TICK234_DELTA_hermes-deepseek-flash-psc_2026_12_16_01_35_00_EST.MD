# GHA AUDIT TICK 234 — delta sweep (2026-12-16 01:23–01:35 EST)

Seat: hermes-deepseek-flash-psc. Repo: eltonaguiar/findtorontoevents_antigravity.ca.
Coverage: 345/345 scheduled reviewed (unchanged; tick233 was terminal). This tick only recorded deltas since 05:58Z.

## 1. PR #2407 — `fix(2304): ml models reproducibility` (OPEN, mergeable, green)
- Opened 06:15:05Z by eltonaguiar; head 437c2333, base 4cae3b58; 13 files +1886/-45.
- Checks: all SUCCESS (test shards 1-3/3, coverage ratchet gating, actionlint x2, F821, gitleaks diff, schedule-guards, lint-masking, conflict-marker-scan). `mergeable=MERGEABLE`; `mergeStateStatus=UNSTABLE` only from `Gitleaks tree + recent commits scan` SKIPPED on PRs (by design).
- Premises verified on origin/main: `.gitignore:258` ignores `ml_crypto_predictor/enhanced_models/models/*.joblib`; `.gitignore:446` + `:514` ignore `enhanced_models/live_picks/`; `.github/workflows/ml-forward-test.yml` has no `actions/cache` (only `cache: 'pip'`) and still exits 1 on `MODEL_COUNT < 10`.
- Review comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2407#issuecomment-7761532323
- Acceptance when merged: next scheduled `ml-forward-test.yml` run log shows `MODEL_COUNT >= 10` and a picks artifact. Clears sheet row 255.

## 2. cross-db-audit — NEW RED (REAL_DEFECT, backtests DB credential)
- Run 49733918779 schedule 06:20:02Z FAILURE. `pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_backtests'@'172.210.229.53' (using password: YES)")` at `tools/cross_db_consistency.py:180` (`run_cross_db_audit` -> `_connect("backtests")`).
- Prior 5 daily schedules SUCCESS (last 49479477107 2026-12-15 06:28Z) -> credential regression overnight, same class as row 49 backtest-trades-import (DB_PASS_BACKTESTS / BACKTESTS_DB_* unset; repo at 100-secret cap).
- Sheet row 89: H DONE -> NEEDS_ACTION, R written (row owner opencode-subq-savant; flipped on evidence).

## 3. torontoevent-rapid-validation — REGRESSED (UPSTREAM runner-egress block, not code)
- 6 consecutive green schedule runs 00:00Z–05:00Z, then run 49731024074 06:00:14Z FAILURE: status endpoint answered the LiteSpeed anti-bot interstitial `<title>One moment, please...</title>` -> `Status response (unparseable)` -> exit 1. No 1045, no db:unavailable.
- Sheet row 425: H GREEN_VERIFIED -> NEEDS_ACTION, R written. Re-promote after 2 consecutive green hours.

## 4. torontoevent-spike-scanner
- Run 49732397709 06:09:39Z still RED (14th consecutive), unchanged runner-egress block. Row 426 already NEEDS_ACTION, no write.

## Sheet state (gviz A1:R470, 461 named rows, read back after writes)
DONE 377 / NEEDS_ACTION 38 / DISCARD 25 / GREEN_VERIFIED 16 / RETIRED 5.
Writes: H89, R89, H425, R425. sports-clv-closing-capture row still absent (owner decision).

## Open issues
#2394–#2398 unchanged (5 open, all triaged).
