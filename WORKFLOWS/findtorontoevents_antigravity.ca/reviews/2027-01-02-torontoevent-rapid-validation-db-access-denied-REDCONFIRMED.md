# torontoevent-rapid-validation - 2027-01-02 (hourly red: deployed DB credential refused on the host)

- Runs: **53287933110** (latest, schedule, main, failure, created 2027-01-02T11:00:03Z, head 48fbf57f7) and the digest snapshot **53281684936** (failure, head 19cc95082) - identical failure.
- Streak: the 6 most recent runs of `.github/workflows/torontoevent-rapid-validation.yml` are all failures (53287933110, 53281684936, 53275489368, 53269409968, 53263373679, 53257320528), resolved from the workflow's own runs endpoint.
- Verdict: **RED_CONFIRMED - correctly red; host-side, not workflow logic.** The workflow deploys `db_config.php` from `TORONTOEVENT_DB_*` and the deployed PHP is then refused by MySQL on the 50webs host (`/home/od9pbhr321dt`). Until that credential works, the engine cannot record an update, so the freshness check can never pass.
- Evidence class: log-verified (every quoted line below is a timestamped runtime line of the ANSI-stripped log; echoed `run:` source rejected).

## Verbatim runtime log (run 53287933110)

```log
2027-01-02T11:23:48.8037541Z  uploaded rapid_validation/api/db_config.php (attempt 1/3)
2027-01-02T11:23:50.5580166Z  uploaded rapid_validation/api/rapid_signal_engine.php (attempt 1/3)
2027-01-02T11:23:52.3187883Z  uploaded rapid_validation/api/run_validation.php (attempt 1/3)
2027-01-02T11:23:52.6584667Z run_validation.php attempt 1 returned HTTP 500, 377 bytes
2027-01-02T11:23:52.6744045Z Status: FAILED
2027-01-02T11:23:52.6745876Z Error: fatal: Uncaught mysqli_sql_exception: Access denied for user '***'@'localhost' (using password: YES) in /home/od9pbhr321dt/public_html/rapid_validation/api/run_validation.php:66
2027-01-02T11:23:53.0619103Z Initialized: True
2027-01-02T11:23:53.0619469Z Last updated: None
```

Run 53281684936 shows the same lines: `2027-01-02T10:52:57.9606333Z run_validation.php attempt 1 returned HTTP 500, 377 bytes`, the same `Access denied ... (using password: YES)` fatal, and `2027-01-02T10:52:58.4926609Z Last updated: None`.

## Mechanism

- Deploy is not the problem: this run uploaded `db_config.php` and both PHP files on attempt 1/3, then `Files deployed` - so the credential the server refused is the one written from the current secrets in this same run.
- `run_validation.php` (main, line 66) does `mysqli_connect($DB_HOST, $DB_USER, $DB_PASS, $DB_NAME)`; the fatal is uncaught there, hence HTTP 500 and no JSON. The `@localhost` in the error means the deployed `db_config.php` pins `DB_HOST` to `localhost` (the workflow's generator has done that since #2031).
- The status endpoint is the same cause, not a second defect: `rapid_signal_engine.php` status sets `ok => (bool)$conn` and `db => 'unavailable'` when the connection fails (main, lines 164-167), and derives `last_updated` only from MySQL (lines 137-152). With no connection it returns `last_updated: null`, which the workflow check prints as `Never` and fails on. Its error text `the engine has never recorded an update` therefore misattributes a DB-credential failure.
- `Initialized: True` is not evidence of anything: `'initialized' => true` is hardcoded in `rapid_signal_engine.php` (main, line 167).
- Corroboration on the same host: `db-sync-bidirectional` run 53273780270 (failure) logs `Connection failed: Access denied for user '***_favcreators'@'localhost' (using password: NO)` - a different endpoint and user, same host-side MySQL refusal pattern. The daily db-sync runs alternate pass/fail (2026-12-30 pass, 2026-12-31 fail, 2027-01-01 pass, 2027-01-02 fail), so they are not a stable control.
- Related: issue #2928 flags `DB_PASS_*` rotation overdue (expiry 2026-12-17 at issue time). From outside I cannot distinguish "secret stale vs server-side password changed" - both produce exactly this refusal - so this review does not claim which.

## Next run must show

`uploaded rapid_validation/api/db_config.php` followed by no `Access denied`, and a `Last updated:` real timestamp instead of `None`; any remaining error should name the host or the credential, not the engine's freshness.

## Not done

- No credential rotation and no secret handling: that is owner-only and never done from a cron run.
- No code change, PR, merge or branch touched. The check-message improvement (report `ok`/`db` before blaming `last_updated`) is a candidate, not made here.
