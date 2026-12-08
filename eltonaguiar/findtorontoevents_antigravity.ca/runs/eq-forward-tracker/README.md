# eq-forward-tracker.yml

Workflow file: `.github/workflows/eq-forward-tracker.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48168566690 | workflow_dispatch | completed | cancelled | 2026-12-08T21:44:19Z |
| 47997149507 | schedule | completed | failure | 2026-12-08T05:48:36Z |

## Review verdict: RED

- root cause: Regression gate: EQ-04 replay pf 1.58 vs hub 1.54 (mean 1.3945 vs 1.3423); forward emit halted
- action: Owner decision: stale hub stats vs changed replay; do not loosen gate

_reviewed snapshot 2026-12-08_