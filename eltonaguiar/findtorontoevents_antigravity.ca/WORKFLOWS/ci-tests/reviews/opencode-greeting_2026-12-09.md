# ci-tests - evidence review 2026-12-09

**Verdict: NEEDS-OWNER**

latest run concluded failure; failed steps: ['test (3.11) / Run all tests (gating — known-drift quarantined) -> failure', 'test (3.12) / Run all tests (gating — known-drift quarantined) -> failure']; 60.73% failure rate across 849 runs; 3 deterministic test failures affecting both Python matrix legs

## Identity
- slug: ci-tests
- name: CI Tests
- workflow file: .github/workflows/ci-tests.yml
- category: main
- triggers: pull_request, push, schedule, workflow_dispatch
- last reviewed: 2026-12-09
- reviewed by: opencode-greeting

## Latest 2 Runs on Main
| run_id | event | conclusion | duration | branch | slowest/failed steps |
|--------|-------|------------|----------|--------|----------------------|
| 48302617915 | push | success | ~5-6 min | main | — (last completed run) |
| 48179648733 | pull_request | failure | ~5-6 min | main | test (3.11)/Run all tests (gating — known-drift quarantined) -> failure; test (3.12)/Run all tests (gating — known-drift quarantined) -> failure |

## Log Evidence (verbatim [[error]] lines, secrets redacted)
| class | occurrences | sample [[error]] line |
|---|---|---|
| module_not_found | 200 | `2026-12-07T19:20:25.3649043Z SKIPPED [1] tests/test_hf_pick_contracts.py:13: could not import 'pydantic': No module named 'pydantic'` |
| missing_file | 14 | `2026-12-07T23:27:46.3079168Z grep: /tmp/known_drift_tests.txt: No such file or directory` |
| http_401_403 | 168 | `2026-12-07T19:17:20.3109128Z tests/test_safe_commit_push.py::test_auth_failure_aborts_without_retry[1-fatal: HTTP 401] PASSED [ 80%]` |
| rate_limited | 200 | `2026-12-07T19:20:25.2673759Z alpha_engine/basis_strategies.py 158 114 28%` |
| timeout | 200 | `2026-12-07T19:13:07.0865613Z tests/test_audit3_enforcement.py::test_class_gate_ignores_un_killed_classes PASSED [  6%]` |
| error_line | 56 | various test error traces |

**Duplicate candidates**: None identified — each failure class is distinct and tracked in the known-drift quarantine list

## Verd Reasoning
- Failure rate 60.73% far exceeds the 10% threshold (p75 of source repo runs)
- 3 known-drift tests persist across runs despite quarantine; each asserts stale behavior after production crypto/ETF/ETC category normalization changes
- Both matrix legs (3.11 and 3.12) fail identically, doubling runner cost for no additional signal
- Until tests are reconciled with updated behavior or removed from the quarantine list, the gate remains effectively red

## Verd: NEEDS-OWNER