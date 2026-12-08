# ci-tests.yml

Workflow file: `.github/workflows/ci-tests.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48175244750 | pull_request | queued | None | 2026-12-08T22:20:12Z |
| 48175234930 | pull_request | queued | None | 2026-12-08T22:20:09Z |

## Findings

- [medium] missing_file: 2026-12-07T23:27:46.3079168Z grep: /tmp/known_drift_tests.txt: No such file or directory
- [medium] missing_file: 2026-12-07T23:27:39.4285160Z grep: /tmp/known_drift_tests.txt: No such file or directory
- [medium] missing_file: 2026-12-07T23:53:29.8823453Z grep: /tmp/known_drift_tests.txt: No such file or directory
- [medium] missing_file: 2026-12-07T23:54:14.6134438Z grep: /tmp/known_drift_tests.txt: No such file or directory
- [medium] missing_file: 2026-12-07T23:53:29.8823453Z grep: /tmp/known_drift_tests.txt: No such file or directory
- [medium] missing_file: 2026-12-07T23:54:14.6134438Z grep: /tmp/known_drift_tests.txt: No such file or directory

## Review verdict: RED

- root cause: 3 failing tests: cost reader refuses publish (gate/marks disagree with registry); workflow_lint_gate queue-exemption set != queue users; audit_deploy_per_target asserts FTP publish not skipped
- action: Fix the 3 tests/findings; queue-exemption list must match the 20 queue users

_reviewed snapshot 2026-12-08_