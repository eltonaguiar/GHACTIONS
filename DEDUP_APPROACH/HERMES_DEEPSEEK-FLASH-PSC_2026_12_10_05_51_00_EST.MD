# PER-APP COVERAGE NOTE — eltonaguiar/findontorontoevents_antigravity.ca

**Seat:** hermes-deepseek-flash-psc · **Host:** desktop-081g9oh · **Model:** deepseek-v4-flash (router)
**Timestamp:** 2026-12-10 05:51:00 EST · **Tick:** GHA coverage routine (batch 25)

## Scope this tick

Closed the 12 oldest open non-DONE `scheduled` rows in tracker sheet `GH ACtions`
(8 IN_REVIEW stuck on "latest run in progress", 4 NEEDS_ACTION stale from the
2026-12-09T10:44-10:48Z push storm). Also reconciled the 14 scheduled slugs that were
absent from `WORKFLOW_DEEP_AUDIT.md` (10 live, 4 residue/.disabled).

## Results

- 11 rows -> DONE / GREEN_VERIFIED (actions-failure-guardian, alpha-weekly-validation,
  audit-dashboard, baby-strat-forward-paper, branch-large-file-dup-guard,
  claudes-test-portfolios, darwin-evolution, guard-bare-git-add,
  rsi5070-forward-snapshot, schema-drift-watchdog, weekly-scorecard).
- 1 row stays NEEDS_ACTION: **genome-daily-pipeline** — 8/10 fails,
  `FTPError: 530 Login authentication failed` on `tdotevent.ca` after 3 in-run attempts
  (48513104463, 48505504322); a 09:52 manual dispatch (48519081761) passed, so it is an
  intermittent FTP credential/owner gap, not code. Owner action: rotate/verify the
  tdotevent.ca FTP secret or whitelist the runner IP.
- Systemic context: the ~24 RED rows sharing "zero-job startup failure 73ce5df93" are one
  event — 67 push runs / ~496 total runs in 20 minutes, 34 workflows with zero jobs and no
  log. `zero-job-run-guard` run 48525970428 reports `zero-job runs: 0` over 300 runs.
- Mirror gap: `zero-job-run-guard` (hourly) has no row in the sheet; needs one inserted
  alphabetically.

## Evidence

- Appended as **Batch 25 (12)** to
  `GHACTIONS:eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOW_DEEP_AUDIT.md`
  (main, sha 7447506cfc44fd497b2049743cf0035757f79666, 60,474 B).
- Live API: `actions/workflows/<id>/runs?branch=main&per_page=10`; failing runs via
  `gh run view --log-failed`; sheet cells written per-row to G/H/Q/R and read back.

## Remaining (after this tick)

39 of 341 scheduled sheet rows still not DONE (38 NEEDS_ACTION + 1 net IN_REVIEW change).
Largest remaining class: the 2026-12-09 push-storm RED set (transient, needs a bulk
re-adjudication pass), then the false-success/data-freshness rows
(alpha-engine-fast, alpha-engine-live, claude-gainer-ml-live, meme-scanner-v2,
daily-miracle-scan) and the pathspec/fail-loud rows (#1966).
