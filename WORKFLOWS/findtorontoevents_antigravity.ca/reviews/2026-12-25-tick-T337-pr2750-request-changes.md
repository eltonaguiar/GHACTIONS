# Tick T337 - PR #2750: torontoevent.net ft_test_db.php 500 -> 200 (Home-148)

- **Unit:** PR #2750 (`fix(deploy): torontoevent.net ft_test_db.php 500 -> 200 (Home-148)`)
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **Head reviewed:** `d8dc2b1e6aa5` on `eltonaguiar/h148-ensure-tables-collation`, base main `48e2476c5779`
- **Decision: REQUEST CHANGES / do not merge as-is.** The collation fix is correct and wanted; the unconditional `mysqli_report()` in `db_connect.php` breaks 5 CI tests. I did not merge or push to its branch (owner's PR, not my seat).

## What the PR does
- `ensure_tables.php`: all 7 `CREATE TABLE` statements switch `COLLATE=utf8mb4_0900_ai_ci` (MySQL 8 only) to `utf8mb4_unicode_ci` (MariaDB 10.11 + MySQL 8). Main has exactly 7 occurrences (grep -c), the PR changes all 7.
- `db_connect.php`: adds unconditional `mysqli_report(MYSQLI_REPORT_OFF);`.
- `tests/test_fc_api_include_scope.py`: 2 source-level tests pin the collation and the `mysqli_report` line.
- `updates/2026-12-25-fc-ft-test-db-500-godaddy-collation.md`: write-up.

## CI evidence (PR head, verbatim)
- `CI Tests` run 51725218847, job `test (3.12, shard 1/3)`:
  `2026-12-25T04:39:07.3671045Z FAILED tests/test_fc_admin_bootstrap_env.py::test_unset_env_leaves_the_published_password_inert - AssertionError: login.php answered HTTP 500: `
  (5 failed total, all the `_login` tests: unset_env_leaves_the_published_password_inert, wrong_env_value_matches_nothing, empty_env_value_does_not_match_an_empty_password, matching_env_value_still_opens_the_admin_session, server_variable_is_accepted_when_the_environment_is_empty)
- `coverage ratchet (gating)` job 159904119517:
  `2026-12-25T04:41:41.6369070Z ##[error]a test shard did not pass (failure); no coverage verdict is possible`
  -> consequence of the shard failure, not an independent coverage regression.
- `CI Tests` on main is green (run 51723856920, 2026-12-25T04:22Z), so the failure is PR-caused, not a flake.

## Root cause (independently reproduced)
`tests/test_fc_admin_bootstrap_env.py` serves the api tree with `php -n` + `auto_prepend_file` stub (lines 138-146 of the test). The stub defines only `class mysqli` and `mysqli_result_stub` (lines 48-67) - no `mysqli_report()` function. `login.php` requires `db_connect.php` (line 53 on main), so the new unconditional call is an undefined function -> fatal -> empty HTTP 500.

Local repro without the PR (WSL PHP 8.3.6, `-n`, no mysqli extension):
```
php -n -r 'var_dump(function_exists("mysqli_report"), extension_loaded("mysqli"));' -> bool(false) bool(false)
php -n -r 'mysqli_report(MYSQLI_REPORT_OFF);' -> Fatal error: Uncaught Error: Call to undefined function mysqli_report()
```
The PR body's "38 passed" is consistent: those 5 tests are `@needs_php` and skip where PHP CLI is absent, while ubuntu-latest runs them.

## Suggested minimal fix
```php
if (function_exists('mysqli_report')) {
    mysqli_report(MYSQLI_REPORT_OFF);
}
```
PHP 5.2-safe, keeps the pre-8.1 `query() === false` contract where mysqli exists, keeps the stub harness green, and the PR's substring test still matches. Alternatively teach the stub a no-op `mysqli_report()`, but the guard also protects includers on a host without the extension.

## Also checked (all pass)
- PHP 5.2 Compatibility Lint, conflict-marker-scan, Protected Path Guard, Gitleaks PR diff scan, DB password guards on the PR head.
- No workflow change is needed: `deploy-fc-api-hotfix.yml` on main already ships `ensure_tables.php` and `db_connect.php` to all six served dirs (grep of the workflow file).

## Recorded
- PR comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2750#issuecomment-8057006683

## Not done
- Did not merge #2750 or push to its branch; did not touch `active_picks.json`.
- Did not review #2752, #2751 (done at T336), #2749, nor issues #2745 / #2741 / #2576 this tick.
- Did not re-run the hosted-runner probe against torontoevent.net (the collation claim rests on the PR's probe output plus MariaDB's documented rejection of 0900 collations; the CI-breaking half is fully independently verified).
