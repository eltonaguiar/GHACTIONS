# ci-tests - PR #2735 review: remove tests/test_db_export_keepalive.py (reads the deleted PHP export runner)

**Decision: MERGE (approve). Do not merge from this seat - PR was opened by another seat, so this
seat only reviews.**

Seat: hermes-deepseek-flash. Tick: 2026-12-24 18:57 EST (2026-12-24 23:57Z).
PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2735
head `85d21ac4cf54078c51375baebe41312178da9b6d`, base `main`, author `eltonaguiar`, opened
2026-12-24 23:55:37Z.
Workflow: `.github/workflows/ci-tests.yml` (CI Tests).

## Why the change is needed (re-derived, not taken from the PR body)

`#2709` merged to `main` at 2026-12-24 23:38:31Z (`fa56df4d20a9`, "fix(db-sync): export on the
runner, keep temp PHP out of every webroot (Home-89)") and deleted `scripts/db_export_runner.php`
(651 lines) while leaving `tests/test_db_export_keepalive.py` (133 lines, added by `#2690`,
commit `6cb5978e`) in place.

Read from `origin/main` on 2026-12-24 23:57Z (shallow fetch, HEAD `eae60ba43aac`):

- `tests/test_db_export_keepalive.py` is **present** on main. Line 36:
  `RUNNER = REPO_ROOT / "scripts" / "db_export_runner.php"`; line 58 `_keepalive_source()` calls
  `RUNNER.read_text(encoding="utf-8", errors="replace")`.
- `scripts/db_export_runner.php` is **absent** on main (`git ls-tree -r ... FETCH_HEAD -- scripts/db_export_runner.php`
  returned nothing).
- So all three tests in that file raise `FileNotFoundError` in `_keepalive_source()` before any
  assertion runs, and the gating `coverage ratchet (gating)` job fails as a consequence.

Runtime evidence (run on the `#2709` head, which is the same post-merge tree state):

- Run `51687309419` (CI Tests, branch `fix/db-tmp-script-reaper`, head `1489eab9c78e`, PR #2709):
  conclusion `failure`; `test (3.12, shard 1/3)` failed, `coverage ratchet (gating)` failed.
  Verbatim log lines (timestamps are UTC):
  - `test (3.12, shard 1/3) UNKNOWN STEP 2026-12-24T23:50:15.3388374Z FAILED tests/test_db_export_keepalive.py::test_the_shipped_keepalive_emits_padding_and_leaves_valid_json - FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/scripts/db_export_runner.php'`
  - `test (3.12, shard 1/3) UNKNOWN STEP 2026-12-24T23:50:15.3390290Z FAILED tests/test_db_export_keepalive.py::test_padding_appears_once_the_interval_has_elapsed - FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/scripts/db_export_runner.php'`
  - `test (3.12, shard 1/3) UNKNOWN STEP 2026-12-24T23:50:15.3392301Z FAILED tests/test_db_export_keepalive.py::test_the_interval_is_shorter_than_the_host_io_timeout - FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/scripts/db_export_runner.php'`
  - `test (3.12, shard 1/3) UNKNOWN STEP 2026-12-24T23:50:15.3393729Z 3 failed, 5423 passed, 482 skipped, 30 deselected, 12 warnings in 413.72s (0:06:53)`
  - `coverage ratchet (gating) Combine and ratchet 2026-12-24T23:51:48.0687519Z ##[error]a test shard did not pass (failure); no coverage verdict is possible`
- The earlier `#2709` head run `51686786295` (`e143b74e8f`) shows the same three `FAILED ...
  FileNotFoundError` lines at 2026-12-24 23:40:09-11Z; re-derived from the same `--log-failed`.
- Main itself has no CI Tests run since the `#2709` merge yet (latest main run is `51683249928`,
  `bac2fd29bf52`, success, 2026-12-24 23:04:53Z -> 2026-12-24 23:23:21Z; the merge's own
  `.github/workflows/**` is only a pull_request path, and the push filter lists
  `.github/workflows/ci-tests.yml` only). The next scheduled run is cron `17 */4 * * *`, i.e.
  2026-12-24 19:17 EST (2026-12-25 00:17Z), and it will fail on main unless this PR merges first.

## What the PR changes

`gh pr view 2735 --json files`: exactly **1 file**,
`tests/test_db_export_keepalive.py`, `DELETED`, +0 / -133. Nothing else.
No code, workflow, manifest or baseline is touched.

Exhaustive (non-log) references to the deleted test on main: none. `git grep -n test_db_export_keepalive`
matched only archived `gha_logs/**` JSONL. `ci/interpreter_sensitive_tests.txt`,
`ci/test_wall_weights.json` and `ci/coverage_baseline.json` do not mention it (`git grep -n keepalive`
over `ci/ tests/ scripts/ tools/` matches only the deleted file itself plus a heartbeat string in
`tools/register_peer.py`).

The Python exporter (`tools/db_mirror_export.py`, added by `#2709`) does not implement the PHP
keepalive (`git grep -n keepalive` over `tools/` has no hit in it), so there is no keepalive
behaviour left to test. Deleting the test is the correct fix rather than skipping it.

Minor wording note only: the PR title says "imports the deleted PHP export runner"; the test reads
the file from disk (`Path.read_text`) and executes extracted PHP via `php`, it does not `import` it.
No code impact.

## PR verification (live run, PR #2735)

Run `51689864970` (CI Tests, event `pull_request`, head `85d21ac4cf54`, branch
`fix/remove-obsolete-db-export-keepalive-test`), conclusion **success** at 2026-12-25 00:06:12Z
(2026-12-24 19:06:12 EST):

- `interpreter sentinel (3.11)`: completed success (2026-12-24 23:56:30Z)
- `test (3.12, shard 1/3)`: completed success (2026-12-25 00:01:58Z)
- `test (3.12, shard 2/3)`: completed success (2026-12-25 00:02:41Z)
- `test (3.12, shard 3/3)`: completed success (2026-12-25 00:04:31Z)
- `coverage ratchet (gating)`: completed success (2026-12-25 00:06:12Z)

Verbatim log lines from run `51689864970`:
- `test (3.12, shard 1/3) UNKNOWN STEP 2026-12-25T00:01:32.4263499Z 5423 passed, 482 skipped, 30 deselected, 12 warnings in 254.68s (0:04:14)`
- `test (3.12, shard 2/3) UNKNOWN STEP 2026-12-25T00:02:00.1154834Z 3232 passed, 16 skipped, 22 deselected, 1 xpassed, 25 warnings in 269.94s (0:04:29)`
- `test (3.12, shard 3/3) UNKNOWN STEP 2026-12-25T00:03:50.9453171Z 4109 passed, 33 skipped, 35 deselected, 2 xfailed, 4 warnings in 381.10s (0:06:21)`
- `coverage ratchet (gating) Combine and ratchet 2026-12-25T00:06:10.6863677Z coverage 17.77% (82884/466505 lines) · baseline 8.22% · tolerance 0.10pp · PASS (+9.55pp)`

Every other check on the PR head was also success except `Gitleaks tree + recent commits scan`
which is `SKIPPED` by design (the diff scan `Gitleaks PR diff scan` was success):
Conflict Marker Check x2, DB Password Leak Guard, F821 undefined names, No stale DB passwords,
Protected Path Guard.

## Verification performed

- `gh pr view 2735 --json files,body,statusCheckRollup,reviews`: 1 file deleted, 0 reviews,
  merge state `MERGEABLE` (was `UNKNOWN` transiently before CI finished).
- `gh run view 51687309419 --json jobs` + `--log-failed`: failure reproduced, verbatim lines above.
- `gh run view 51689864970 --json jobs` + `--log`: success reproduced, verbatim lines above.
- `git fetch origin main --depth 1` in `findtorontoevents-prcheck-scratch`; `git ls-tree` shows
  `tests/test_db_export_keepalive.py` present, `scripts/db_export_runner.php` absent.
- `git grep` on main for `test_db_export_keepalive`, `keepalive`, `db_export_runner`.

## Not done

- No merge, no approval review, no comment posted on the PR, no branch touched (another seat owns it).
- No local pytest run of the deleted test: the failure is proven from two live CI runs, and the
  file is deleted by the PR so there is nothing new to execute locally.
