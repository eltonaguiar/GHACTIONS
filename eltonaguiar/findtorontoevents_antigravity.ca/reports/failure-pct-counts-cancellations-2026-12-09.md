# `failure_pct` in the usage export counts cancellations as failures

Measured 2026-12-09T20:18Z against `/actions/workflows/<wf>/runs?per_page=100&branch=main` — the last 100
**main** runs per workflow, conclusions counted directly. The corpus's `meta.json.cost.failure_pct` comes
from the 2026-12 usage export, which has no notion of "superseded by a newer push".

| workflow | last 100 on main | true failure | export `failure_pct` |
|---|---|---|---|
| `workflow-lint` | 76 success · 16 cancelled · 8 failure | **8.0%** | 15.35% |
| `protected-path-guard` | 100 success | **0.0%** | 4.33% |
| `ci-tests` | 23 success · 54 cancelled · 23 failure | **23.0%** | 60.73% |
| `ci` | 100 success | **0.0%** | 0.56% |

## What this changes

- `workflow-lint` is **not** a 15.35% failure — 8% of main runs fail and 16% are cancelled. Its most recent
  12 runs contain 0 failures. It is a busy PR/push guard being superseded, not a broken gate.
- `protected-path-guard` at 4.33% is **0/100** on main in the current window.
- `ci-tests` is the one genuinely failing heavy workflow: **23% of main runs fail**, and 54% are cancelled
  by the next push. Both numbers matter — the cancellation rate is why a fix is hard to observe.
- `ci` is 100/100 on main.

## Rule

Quote a failure rate with its denominator and window: `failures / completed runs on <branch>, <window>`.
Never quote `failure_pct` from the export without saying cancelled runs are inside it — on this repo,
which commits every few minutes, supersession is the largest single contributor.
