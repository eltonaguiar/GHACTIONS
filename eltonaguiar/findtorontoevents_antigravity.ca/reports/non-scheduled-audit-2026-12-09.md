# Non-scheduled workflow audit — 2026-12-09

Per gha-audit Step 3: classified the 73 active non-scheduled workflows by trigger + run volume.

## DISABLE candidates (dispatch-only, ≤2 runs/30d — one-off fixes, consume 0 min while disabled)
- ops-ftp-docroot-test, ops-ftp-matrix, ops-ftp-names, ops-htaccess-audit (1 run each)
- deploy-movies-status-oracle, deploy-movieshows2, ops-ftp-docroot-probe, ops-ftp-locate,
  ops-ftp-php-test (2 runs each)

## Dispatch-only but ACTIVE (manual runs; review value before touching)
- deploy-movieshows-all (30), runner-smoke-test (30), pick-flow-snapshot-fast (9),
  closed-picks-command (8), deploy-movieshows3-hotfix (8), runner-smoke-test-linux (8),
  battleground-mass-backtest (5), clear-channel-command (5), db-credentials-test (5),
  deploy-bestiejob-page (5), fix-ghost-cards (5), mysql_dedup_fix (5),
  deploy-fc-api-env-godaddy (4), deploy-fc-api-hotfix (4)

## Event-driven push/PR (keep; consider paths: filters for docs-only changes)
- ci, ci-tests, conflict-marker-check, db-password-leak-guard, f821-gate, hypothesis-registry-guard,
  masking-policy-lint, money-ready-registry-gate, no-stale-db-passwords, panel-filename-guard,
  php52-compat-lint, pick-data-quality-gate, picks-now-refresh, picks_dispatch, quant-auditor-fast-pr,
  rapid-validation-claudecode_feb152026, schedule-guard-gate, secret-scan, signal-engine,
  tribunal-runtime-gate, verification-tests, workflow-lint, guard-ops-workflows, fetch-movies,
  kimi-fetch-movies, deploy-fte-events-json, deploy-fte-index, deploy-competition-to-site (30 each)

## Reusable workflow_call (BY_DESIGN)
- _dynamic-runner-template, _schedule-fields, gha-scan-job

## Next actions
1. Disable the 9 near-unused dispatch-only workflows (safe, 0 min).
2. For the 14 active dispatch-only: confirm each has a human operator before keeping.
3. Consider paths: filters on ci/ci-tests and deploy-* push workflows (docs-only skips).
4. Financial-workflow consumer check (Step 5) is the remaining slice.

* 2026-12-08 23:08:53
