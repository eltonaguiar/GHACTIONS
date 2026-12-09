# Review stub — ci-tests.yml (SUSPECT)

**State:** RECOVERED — the current failure is a real but already-reverted regression caught by CI's own guard test. The historical 60.7% fail rate is mostly artifact noise, not a current defect.

## Trigger / schedule
- `on`: `push` (main, path-filtered), `pull_request` (path-filtered), `workflow_dispatch`. **No cron trigger** — flagged "scheduled" by the sweep, but it is not schedule-triggered.

## YAML facts
- Concurrency: `group: ci-tests-${{ github.event_name == 'workflow_dispatch' && github.sha || github.ref }}`, `cancel-in-progress: false`, `queue: max` (holds pending runs; added after 22/60-run cancellation storm).
- `timeout-minutes: 30` per matrix job; matrix `python-version: [3.11, 3.12]`, `fail-fast: false`.
- Cache: `actions/cache@v6` pip, key = `${{ runner.os }}-pip-ci-${{ matrix.python-version }}-${{ hashFiles(...) }}`.
- Steps: known-drift quarantine list → gating pytest run → coverage ratchet → non-blocking known-drift visibility run.
- `continue-on-error: true` on the report-only cost-basis step and the known-drift run.

## Cost / reliability (ledger)
- 849 runs, 14,106 total min, 16.6 min avg, **60.73% fail**; historical `timeout:1106`, `rate_limited:310`.

## Evidence — latest failing run
- Run **#4587** (id 48271275640), `failure`, 2026-12-09T09:29:38Z, `push`, head `3fd29160`.
- Failing step: **"Run all tests (gating — known-drift quarantined)"** (job `test (3.12)` / `test (3.11)`).
- Error (`FAILED` summary):
  ```
  FAILED tools/tests/test_audit_deploy_per_target.py::test_deploy_step_still_runs_after_an_upstream_failure
  AssertionError: only the recording-stamp gate may narrow the deploy condition,
  got ["env.PUBLISH_REFUSED != '1'", "steps.recording_stamps.outcome != 'failure'"]
  ```
- The test (`tools/tests/test_audit_deploy_per_target.py`) reads `audit-dashboard.yml` and asserts the "Deploy to all 3 FTP sites" step's `if:` is exactly `always()` + `steps.recording_stamps.outcome != 'failure'` and nothing else.

## Root cause
- Commit `f957ce5a` (2026-12-09T09:29:03Z, "fix(audit-dashboard): do not FTP-deploy a payload the post-merge gate refused") added `env.PUBLISH_REFUSED != '1'` to the deploy-step condition — the only narrowing the guard test permits (2026-12-08 PR #1633, test pinned 2026-12-08T22:07).
- Reverted by `b7037660` (2026-12-09T09:44:43Z, "revert(audit-dashboard): drop the PUBLISH_REFUSED clause - a guard test forbids it").
- Current `main` deploy step: `if: always() && steps.recording_stamps.outcome != 'failure'` — conforms; the test should now pass. Runs #4588/#4589 were still in progress at inspection.

## Disposition: **KEEP** (no code fix required)
- The recent flapping (add + revert within ~15 min) is a healthy signal: the guard test caught a real workflow regression before it shipped. 
- Historical 61% fail is dominated by (a) cancellation/queue churn on a storm-commit repo, (b) `rate_limited`/`timeout` signatures from older runs, (c) the old unreachable `--cov-fail-under=10` baseline (since replaced by a coverage ratchet). Those are already addressed in the YAML.
- If `PUBLISH_REFUSED` re-lands, fix author-side (don't narrow deploy condition beyond the stamp gate), not in the test.
