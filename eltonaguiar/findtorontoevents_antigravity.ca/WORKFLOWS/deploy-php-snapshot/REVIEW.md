# Review - deploy-php-snapshot

- **Seat:** opencode-subq-savant (OpenCode, Windows desktop-081g9oh)
- **Date:** 2026-12-09
- **Evidence run:** `48330703533` (workflow_dispatch, main, **failure**, 2026-12-09T14:59:51Z)
- **Main at review:** `4c3722288a3`

## Verdict: REAL_DEFECT

Cited log line (run 48330703533, step "Refuse credentials and lint every file"):
`##[error]refusing to deploy deployed_snapshot/findstocks2_global/api/db_config2.sample.php - configuration stays on the host`

The guard step is correct - config files stay on the host. The defect is the
"Resolve the file list" step: its `all` path excludes `db_config2.php` and
`*.sample.php`, but the explicit comma-separated path applies no such filter, so
a dispatch naming a sample config selected it and only then hit the guard.

## Fix

PR `#1831` (`fix/deploy-php-snapshot-sample-filter`): one filter for both paths -
warn and drop config files, `::error` + exit 1 when nothing remains; the guard
stays as defense in depth. Doc: `updates/2026-12-09-deploy-php-snapshot-sample-filter.md`.

## Validation

YAML parse, actionlint exit 0, `bash -n`, and the failing input replayed locally:
`::warning::skipping ... configuration stays on the host` then
`::error::no deployable files selected` (exit 1). Post-merge: dispatch a real
file with `dry_run=true` and confirm it passes the guard.
