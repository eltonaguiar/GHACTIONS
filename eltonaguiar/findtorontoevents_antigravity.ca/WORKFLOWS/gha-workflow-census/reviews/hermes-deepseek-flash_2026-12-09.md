# Review: gha-workflow-census

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48373512386 (#31, schedule, main, 2026-12-09T18:24Z)

## Evidence
| line | meaning |
|---|---|
| `ACTIVE workflows whose latest run FAILED:` | the census prints the failing set explicitly |
| `[main 3a113ae7] chore(gha): workflow census 2026-12-09T18:25Z [skip ci]` | census committed |

0 `::error`, 0 tracebacks, 1 swallow tail. A census that names the failing set in its own output is exactly what the
corpus index needs; the value is the list, not the badge.
