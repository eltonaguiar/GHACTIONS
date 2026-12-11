# Re-check after the 14:00Z merge burst — four repos, two genuinely red workflows

Re-check at 2026-12-11 14:10–14:25Z, after PRs #2153/#2154/#2156/#2157 merged into
`findtorontoevents_antigravity.ca` and #60 merged into `antigravity_review_Nov192026`
between 13:58Z and 14:01Z. Machine snapshot: `data/live-state-2026-12-11T1425Z.json`.

Every open PR in all four repos is now closed: `gh pr list --state open` returns an empty
array for `findtorontoevents_antigravity.ca`, `antigravity_review_Nov192026`, `bestiejob`
and `agent_folderframework`. Four issues remain: #2116, #1966, #1843 (findtoronto) and
#51 (antigravity).

## The `test (3.12)` collection failure is gone

This was the blocker that made CI red on *every* PR regardless of contents — a MagicMock
planted in `sys.modules['genome']` made `import genome.mega_mutation_live_tracker` raise
`AttributeError: __spec__` at collection, so the run aborted with exit 2 and executed zero
tests.

- Before: job on PR #2149, `##[error]Process completed with exit code 2`,
  `1 error in 51.64s`, zero tests run.
- After: PR #2153 job 150022040333, `test (3.12) pass 10m 0s`; main re-run
  `48797869266` (2026-12-11T14:01:13Z) is green too.

`test_action_pin_baseline.py` no longer reports the genome pin floor either, since #2149
landed. Both causes documented in `reviews/2026-12-11-PR2144-2150-test312-spec-collection.md`
are now closed.

## Red #1 — `torontoevent-rapid-validation` (server-side, owner-blocked)

Run `48797706150`, 2026-12-11T14:00:21Z, `main`, failure. Also `48787728411` at
13:00:23Z. The workflow has been red since 2026-12-09T08:59:10Z; its last success was
2026-12-07T06:46:16Z. It is now firing hourly, so it will keep reporting until fixed.

```
Error: fatal: Uncaught mysqli_sql_exception: Access denied for user '***'@'132.148.176.163' (using password: YES)
       in /home/od9pbhr321dt/public_html/rapid_validation/api/run_validation.php:66
##[error]the engine has never recorded an update (last_updated=Never)
```

`run_validation.php` falls back to hardcoded credentials unless `rapid_validation/api/db_config.php`
exists on the host:

```php
$DB_HOST = defined('DB_HOST') ? DB_HOST : 'mysql.50webs.com';
$DB_USER = defined('DB_USER') ? DB_USER : 'ejaguiar1_stocks';
$DB_PASS = defined('DB_PASS') ? DB_PASS : 'stocks';
$DB_NAME = defined('DB_NAME') ? DB_NAME : 'ejaguiar1_stocks';
$conn = @mysqli_connect($DB_HOST, $DB_USER, $DB_PASS, $DB_NAME);
```

`db_config.php` is **not in the repo** (no `rapid_validation/api/db_config.php` in
`git ls-files`, and it is not gitignored). The workflow does try to write one — its step is
named "Write torontoevent.net DB config for rapid_validation" — and that step already
measured the same refusal:

```
# server rejects (measured: Access denied for user 'ejaguiar1_events'@'localhost')
```

**Not the credential rotation.** `TORONTOEVENT_DB_USER` and `TORONTOEVENT_DB_PASS` were
rotated at 2026-12-11T12:43:36Z, but this workflow was already failing on 2026-12-09. The
rotation is a coincidence of timing, not the cause.

**Not fixable from the repo.** Two things have to happen on the host, and both need the
owner: grant remote MySQL access for `132.148.176.163` to the events user, or place a
correct `rapid_validation/api/db_config.php` on `torontoevent.net`. Until then the
`rapid_signal_engine.php` status endpoint will keep answering `last_updated: None`, which
is exactly what the gate is built to notice.

## Red #2 — `hardening gates` on `antigravity_review_Nov192026` (quant result, owner decision)

Run `48794044783`, 2026-12-11T13:38:39Z, 17 red runs in the sample. One assertion fails:

```
File ".../tests/test_t4_convention_split.py", line 131, in test_no_daily_bar_engine_fills_on_its_own_bar
    assert (recon.get("within_25bps_pct") or 0) >= 80.0, recon
AssertionError: {'rows_scored': 67317, 'within_25bps': 19866, 'within_25bps_pct': 29.51,
                 'threshold_pct': 80.0, 'meets_threshold': False, ...}
```

94.72% of priced rows are filled on the same bar they were signalled from, and 154 of 159
same-bar engines are not intraday-stamped. That is a measurement of the strategy corpus,
not a defect in the gate — 29.51% is the answer, and the gate is correctly refusing it.
Nothing in the repo should be edited to make this green; see issue #51 and its siblings.
Same conclusion recorded earlier as issue #51's T4 item.

## Two "failures" that were network timing, now resolved

| workflow | run | what the log said | what is true now |
|---|---|---|---|
| Deploy Health Watchdog | `48796332558` 13:52Z | `FAIL net_pair_fingerprint 200 but body is not JSON`, same for `net_goldmine_maintenance` | all three probed endpoints return valid JSON in 0.09–0.41s: `pair_fingerprint` `{ok, engine, version, fingerprints, active_alerts}`, `goldmine_maintenance` `{status, ok, action, dry_run, timestamp}`. The run now reports `success`. |
| Live Trading Monitor Auto Refresh | `48795321824` 13:46Z | `curl: (28) Operation timed out after 45002 milliseconds with 0 bytes received` on `live_prices.php` | the same URL answers `200`, 21,419 bytes, valid JSON with 66 priced symbols, in 0.10s |

Neither needs a code change. The watchdog already retries non-JSON 200 bodies three times;
the 13:52 body was a host-side hiccup, not a schema change.

## The 14:00Z "17 red workflows" was cancellation, not failure

At 14:00–14:01Z, three merges and two scheduled data commits landed within 90 seconds and
ten guard workflows appeared red. Their conclusions are `cancelled`, which the digest and
the `gha-failure-digest` issue (#1843) both count as failure by design. Re-run at
14:01Z, nine of the ten are `success` and the tenth (`CI Tests`, run `48797869266`) was
still in progress with the superseded attempt `48797810804` cancelled behind it:

```
success  conflict-marker-check        success  f821-gate
success  workflow-lint (actionlint)   success  no-stale-db-passwords
success  literal-secret-ratchet       success  fix-survival
success  panel-filename-guard         success  workflow-pythonpath-guard
success  deploy-health-watchdog       running  ci-tests
```

This is the cancel-cascade the repo already documents; it is not a new defect class and no
workflow should be "fixed" for it.

## Out-of-corpus repos

`BESTIEJOB` and `agent_folderframework` are not part of this corpus's `WORKFLOWS` tree but
were in the four-repo scope, so their state is recorded in the JSON snapshot only:

- `BESTIEJOB`: main green. `board invariants` run `48797640713` is green after PR #65
  (`errors=0 warnings=5`, `ratchet: no kind grew`, `PASS`), down from `errors=7` and
  `vendor-sales 6>5`. `README job-row guard` green. The two remaining reds are 2026-12-10
  runs on abandoned branches `fix/purge-vendor-sales-rows` and
  `fix/inbox-guard-vendor-sales`.
- `agent_folderframework`: main green. Every red `COMS acceptance` run in the window is on
  `coms-fix-allmailbox-20261205` or `coms-b1-b5-fixes-20261120`, never on `main`.

## Sheet state

No cell was written. The `googledrive` connector named in
`eltonaguiar/findtorontoevents_antigravity.ca/SHEET_WRITE_GUIDANCE.md` is not available to this
seat, and that document is explicit that a seat without the connector must not report a cell
as written. `SHEET_UPDATE_PACKETS/2026-12-11-freebuff-recheck/` carries the exact one-row
writes, with the mirror row numbers and the instruction to re-resolve each row from live
column A before writing.
