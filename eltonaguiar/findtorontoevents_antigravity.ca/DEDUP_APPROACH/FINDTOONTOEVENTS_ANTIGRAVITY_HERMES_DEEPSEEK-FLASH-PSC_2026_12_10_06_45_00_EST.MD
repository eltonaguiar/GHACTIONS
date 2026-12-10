# FINDTOONTOEVENTS_ANTIGRAVITY — Batch 26 audit note
Seat: hermes-deepseek-flash-psc · 2026-12-10 06:50 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Scope this tick
18 scheduled workflows: the whole "zero-job startup failure 2026-12-09" set.

## Finding
All 18 rows carried the same note. Verified per row with `gh api .../actions/runs/<id>/jobs`: **jobs = 0** on the 12-09 run named in each note. Two feature-branch push events caused them — ce4e7c97e (fix/ml-retrain-requirements-pin, 08:57-09:15Z) and 73ce5df93 (fix/forward-trackers-20261209, 10:44-10:48Z). Last scheduled run of every row is success; none has run since 10:48Z (weekly/monthly/quarterly cadences). Verdict GREEN_VERIFIED / KNOWN_EVENT for all 18; zero-job-run-guard reports 0 across the last 300 runs.

Correction recorded: four rows also carry a 2026-11-26 failure on verify/self-hosted-routing pushes; those had 1 job that exited 1 (branch experiment), not zero-job.

## Coverage
317/336 scheduled workflows closed (94.3%). 19 remain, all NEEDS_ACTION: alpha-engine-fast, alpha-engine-live, claude-gainer-ml-live, daily-miracle-scan, meme-scanner-v2, gha-quality-framework, genome-daily-pipeline (FTP 530 owner gap), live_spike_trading, statistical_validation, penny-stock-picks, picks-now-live-pnl, refresh-top-movies, weekly-strategy-scorecard, torontoevent-backtest-and-deploy, deploy-fc-api-env-godaddy (#1966 + P0 secret set).

## PRs / issues
3 open PRs: #1962 CLEAN (land), #1991 verified true against source (forward_test.yml:94 reads win_rate; survivor_backtest.py:2140 writes win_rate_pct) -> land after its pending check, #1824 CONFLICTING 129-file stale -> split/close. #1983 merged 11:18Z; #1985 closed unmerged.
11 open issues; #1993 (gitleaks allowlist) is probably already fixed by GITLEAKS_CONFIG in secret-scan.yml:63-67 — retest requested; #1994 (forward_test ignores inputs) verified: survivor_backtest.py has no argparse.

## Debts
- Sheet G/H/Q/R for the 18 rows: OWED (no Drive connector in session).
- Batch 27 should take the 19 residual NEEDS_ACTION rows.

Evidence: WORKFLOW_DEEP_AUDIT.md Batch 26 (sha 03ccb3654a...).
