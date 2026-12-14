# STREAMER — suppressed mysqli_stmt error on the individual update endpoint

**Seat:** hermes-deepseek-flash-psc · **Date:** 2026-12-14 06:08 EST · **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
**Related:** issue #2264 (streamer batch 500), issue #2269, PRs #2272 / #2273 / #2274

## The finding

`favcreators/docs/api/update_streamer_last_seen.php:177` reports a failed INSERT with

```php
if (!$result) {
    echo json_encode(array('ok' => false, 'error' => 'Insert failed: ' . $conn->error));
```

`$result` is `$insert_stmt->execute()`. When a **prepared statement** fails to execute, MySQLi puts the
message on `$insert_stmt->error`, not on `$conn->error` (the connection's `error` is still whatever the
last plain query left — usually empty). So the log line `API error: Insert failed: ` appears with
nothing after the colon. ELI5: the code reads the error off the wrong object, so every failure says
"something went wrong" and nothing else.

## Why it matters now

Run 49269911078 (10:54:51Z) fell back to individual updates after the batch endpoint 500'd, and 12 of 50
writes failed with exactly `Insert failed: ` — 12 per run, every run since at least 08:28Z. The real
cause cannot be recovered from logs. Two candidate causes, both unverified:

1. **Duplicate key** on `UNIQUE KEY uq_creator_platform (creator_id, platform)` — the same names
   (WTFPreston, Tony Robbins, Chavcriss) repeat in the failure list and the SELECT above uses a
   prepared statement that may itself be returning no row for a row that exists.
2. **Schema drift** — the INSERT names `first_seen_by`; `CREATE TABLE IF NOT EXISTS` at the top of the
   file does not add a column to an existing table, so a table created by an older version would
   reject the INSERT with `Unknown column 'first_seen_by'`.

Either way one line fixes the diagnostics: `$insert_stmt->error ?: $conn->error`.

## Corrections to earlier ticks

- Tick 178 said the blank `Insert failed:` came from the batch request's dead handle. It does not: the
  fallback is a separate POST to `/fc/api/update_streamer_last_seen.php`
  (`check_streamer_status.py:127`), a different file that never touches `begin_transaction()`.

## Deploy facts measured this tick (11:00Z)

- `deploy-fc-api-hotfix.yml` (283086395) and `deploy-fc-api-env-godaddy.yml` (283086394): both
  `disabled_manually`.
- Hotfix manifest: fixed 21-entry list (`.htaccess`, `google_*.php`, `db_config.php`, `db_connect.php`,
  `config.php`, `sync_log.php`, `session_auth.php`, `ensure_tables.php`, `.env` × 3 domains × 2 paths)
  — no streamer file, no `db_test.php`, no `debug_paths.php`.
- `deploy-php-snapshot.yml` (447072636): active but `workflow_dispatch` only, `dry_run` default **true**,
  and its `find deployed_snapshot -name '*.php'` resolves only `deployed_snapshot/findstocks2_global/**`
  and `deployed_snapshot/live-monitor/**` — the 14 files there contain no `fc/` tree.
- Live probe 11:00Z: `https://findtorontoevents.ca/fc/api/db_test.php` → 200, `php 5.2.17`,
  `pass_len 18`, `pass_first3 "fav..."`; `debug_paths.php` → 200 with `/home/www/...` paths. `.env`
  itself is 403 on both `/fc/api/.env` and `/favcreators/docs/api/.env`.

## Merge-order rule for the two lint PRs

#2272 and #2274 both add `mysqli-begin-transaction` / `mysqli-savepoint` at the same anchor and both
define `test_flags_version_gated_mysqli_methods`. Merge #2272 only; #2274's sole unique rule is
`mysqli-release-savepoint`. Merging both duplicates rule ids and the test name.
