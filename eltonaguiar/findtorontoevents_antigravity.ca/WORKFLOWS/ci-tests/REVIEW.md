# ci-tests

- run_id: 48173506223 (attempt 1)
- event_type: pull_request
- priority_quadrant: Q1
- conclusion: failure on 2026-12-08T22:10:47Z (0.0s)
- **verdict: RED**
- why: run concluded failure
- evidence: run 48173506223 / job log line 948 (missing_file): 2026-12-08T22:12:18.7257416Z [36;1m# "No such file or directory", DESELECTS is empty, and the suite then runs the[0m

## Log evidence

```
   952  2026-12-08T22:12:26.5420632Z ##[group]Run # Skip comment/blank lines: the list keeps explanatory `#` comments, and
   953  2026-12-08T22:12:26.5421121Z [36;1m# Skip comment/blank lines: the list keeps explanatory `#` comments, and[0m
   954  2026-12-08T22:12:26.5421493Z [36;1m# a bare `--deselect=# 2026-10-04: ...` would word-split into a stray[0m
   955  2026-12-08T22:12:26.5421839Z [36;1m# pytest path arg ("file or directory not found: 2026-10-04:").[0m
   956  2026-12-08T22:12:26.5422190Z [36;1m# Issue #1564 item D: this file is written by the step above, so it is absent only[0m
   957  2026-12-08T22:12:26.5422564Z [36;1m# when that step failed or was skipped. Without this guard, grep prints[0m
   958  2026-12-08T22:12:26.5422931Z [36;1m# "No such file or directory", DESELECTS is empty, and the suite then runs the[0m
   959  2026-12-08T22:12:26.5423332Z [36;1m# quarantined known-drift tests — failing for a reason that has nothing to do with[0m
   960  2026-12-08T22:12:26.5423687Z [36;1m# the change under review. Name the real cause instead.[0m
   961  2026-12-08T22:12:26.5423996Z [36;1mif [ ! -s /tmp/known_drift_tests.txt ]; then[0m
   962  2026-12-08T22:12:26.5424532Z [36;1m  echo "::error::/tmp/known_drift_tests.txt is missing or empty — the 'Write known-drift quarantine list' step did not complete. Refusing to run the suite without the quarantine list."[0m
   963  2026-12-08T22:12:26.5425111Z [36;1m  exit 1[0m
   964  2026-12-08T22:12:26.5425639Z [36;1mfi[0m
  9121  2026-12-08T22:17:19.7098980Z tests/test_run_ueps_pickers_active_sync.py::test_sync_skips_picks_with_no_symbol PASSED [ 79%]
  9122  2026-12-08T22:17:19.7123870Z tests/test_run_ueps_pickers_active_sync.py::test_sync_promotes_short_and_swing_picks_too PASSED [ 79%]
  9123  2026-12-08T22:17:19.7168578Z tests/test_run_ueps_pickers_active_sync.py::test_main_calls_sync_after_write PASSED [ 79%]
  9124  2026-12-08T22:17:19.7201006Z tests/test_run_ueps_pickers_active_sync.py::test_main_dry_run_skips_active_sync PASSED [ 79%]
  9125  2026-12-08T22:17:19.9366058Z tests/test_safe_commit_push.py::test_ref_lock_sha_retries_and_verifies_remote[401] PASSED [ 79%]
  9126  2026-12-08T22:17:20.1452575Z tests/test_safe_commit_push.py::test_ref_lock_sha_retries_and_verifies_remote[403] PASSED [ 79%]
  9127  2026-12-08T22:17:20.2524630Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-fatal: HTTP 401] PASSED [ 79%]
  9128  2026-12-08T22:17:20.3610772Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-fatal: HTTP 403] PASSED [ 79%]
  9129  2026-12-08T22:17:20.4689596Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-fatal: Authentication failed] PASSED [ 79%]
  9130  2026-12-08T22:17:20.5779944Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-Permission denied] PASSED [ 79%]
  9131  2026-12-08T22:17:20.6861627Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-fatal: could not read Username] PASSED [ 79%]
  9132  2026-12-08T22:17:20.7941097Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-remote: invalid credentials] PASSED [ 79%]
  9133  2026-12-08T22:17:20.9018896Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-remote: bad credentials] PASSED [ 79%]
  9134  2026-12-08T22:17:21.0120058Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[5-fatal: HTTP 401] PASSED [ 79%]
  9135  2026-12-08T22:17:21.1220448Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[5-fatal: HTTP 403] PASSED [ 79%]
  9136  2026-12-08T22:17:21.2306908Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[5-fatal: Authentication failed] PASSED [ 79%]
  9137  2026-12-08T22:17:21.3400337Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[5-Permission denied] PASSED [ 79%]
  9138  2026-12-08T22:17:21.4484343Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[5-fatal: could not read Username] PASSED [ 79%]
  9139  2026-12-08T22:17:21.5553118Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[5-remote: invalid credentials] PASSED [ 79%]
  9140  2026-12-08T22:17:21.6620565Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[5-remote: bad credentials] PASSED [ 79%]
  9141  2026-12-08T22:17:21.8503629Z tests/test_safe_commit_push.py::test_auth_failure_on_existing_commit_aborts PASSED [ 79%]
  9142  2026-12-08T22:17:22.5252586Z tests/test_safe_commit_push.py::test_retry_exhaustion_is_failure PASSED  [ 79%]
  9143  2026-12-08T22:17:23.3514990Z tests/test_safe_commit_push.py::test_successful_repush_must_reach_remote PASSED [ 79%]
 11434  2026-12-08T22:18:00.0835372Z FAILED tools/tests/test_audit_deploy_per_target.py::test_deploy_step_still_runs_after_an_upstream_failure - AssertionError: FTP publish must not be skipped because the commit/push above it lost the race
 11435  2026-12-08T22:18:00.0836928Z assert "always() && ... != 'failure'" == 'always()'
 11436  2026-12-08T22:18:00.0837429Z   
 11437  2026-12-08T22:18:00.0837734Z   - always()
```

## Jobs (2)

- 147857339616 `test (3.11)` → failure (9 error lines)
- 147857340206 `test (3.12)` → failure (9 error lines)

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
