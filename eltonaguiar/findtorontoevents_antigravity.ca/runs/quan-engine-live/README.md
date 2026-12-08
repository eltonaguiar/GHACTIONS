# quan-engine-live.yml

Workflow file: `.github/workflows/quan-engine-live.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48174648881 | schedule | completed | failure | 2026-12-08T22:16:56Z |
| 48169142890 | schedule | completed | success | 2026-12-08T21:47:25Z |

## Findings

- [high] module_not_found: 2026-12-07T23:17:25.4654779Z Could not import CorrHMATrend: No module named 'paper_trading'
- [high] module_not_found: 2026-12-07T23:18:07.1121840Z 2026-12-07 23:18:07,111 [ERROR] quan_engine.audit_push: audit_trail package not available: No module named 'audit_trail'
- [high] module_not_found: 2026-12-07T23:47:36.7655416Z Could not import CorrHMATrend: No module named 'paper_trading'
- [high] module_not_found: 2026-12-07T23:48:19.7850810Z 2026-12-07 23:48:19,785 [ERROR] quan_engine.audit_push: audit_trail package not available: No module named 'audit_trail'
- [medium] flaky_retry_pass: failed jobs per attempt {"1": 1, "2": 0} -> final attempt passed after a retry
- [medium] flaky_retry_pass: failed jobs per attempt {"1": 1, "2": 0} -> final attempt passed after a retry

_reviewed snapshot 2026-12-08_