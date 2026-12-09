# ci-tests - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded failure; failed steps: ['test (3.11) / Run all tests (gating — known-drift quarantined) -> failure', 'test (3.12) / Run all tests (gating — known-drift quarantined) -> failure']

## Run under review

- run id: `48173506223`  conclusion: `failure`  duration: `0.0s`  branch: ``
- workflow file: `.github/workflows/ci-tests.yml`  triggers: `pull_request, push, workflow_dispatch`  category: `main`
- corpus verdict before this review: `RED`

## What the conclusion says vs what the log shows

The conclusion is `failure`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 200 |
| missing_file | 14 |
| http_401_403 | 168 |
| rate_limited | 200 |
| timeout | 200 |
| error_line | 56 |

### module_not_found
    2026-12-07T19:20:25.3649043Z SKIPPED [1] tests/test_hf_pick_contracts.py:13: could not import 'pydantic': No module named 'pydantic'
    2026-12-07T19:20:25.3650060Z SKIPPED [1] tests/test_pick_schema.py:5: could not import 'pydantic': No module named 'pydantic'

### missing_file
    2026-12-07T23:27:46.3079168Z grep: /tmp/known_drift_tests.txt: No such file or directory
    2026-12-07T23:27:39.4285160Z grep: /tmp/known_drift_tests.txt: No such file or directory

### http_401_403
    2026-12-07T19:17:20.3109128Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-fatal: HTTP 401] PASSED [ 80%]
    2026-12-07T19:17:20.4756111Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-fatal: HTTP 403] PASSED [ 80%]

### rate_limited
    2026-12-07T19:20:25.2673759Z alpha_engine/basis_strategies.py                                      158    114    28%   72-74, 78, 99-164, 173-174, 194-196, 209-218, 233-284, 306-307, 323-340, 361-391,
    2026-12-07T19:20:25.2755329Z alpha_engine/crypto_pairs_arb.py                                      212    100    53%   103, 109-111, 118, 122-123, 126, 133, 139, 142, 213, 223, 225, 227, 232, 236, 238

### timeout
    2026-12-07T19:13:07.0865613Z tests/test_audit3_enforcement.py::test_class_gate_ignores_un_killed_classes PASSED [  6%]
    2026-12-07T19:13:53.2766216Z tests/test_audit3_tribunal.py::test_clear_loser_is_killed PASSED         [  7%]

## Failed steps

- test (3.11) / Run all tests (gating — known-drift quarantined) -> failure
- test (3.12) / Run all tests (gating — known-drift quarantined) -> failure

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 60 (624549 lines) from `runs/ci-tests/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
