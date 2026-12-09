# Review: daily-scrutiny-engine

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48254522370 (#190, schedule, main, 2026-12-09T07:44Z)

## Evidence
| line | meaning |
|---|---|
| `FAIL: 31 strategies with >= 20 resolved rows are 100% one-sided (FINDING#12):` | a **finding**, printed by the audit |
| `[main f6a482ea] chore(audit): daily scrutiny engine report [skip ci]` | the report committed |

## Reading
The word `FAIL` here is the audit's verdict on the DATA, not on itself - and it is the most substantive finding any of
these workflows has produced: **31 strategies with at least 20 resolved rows are 100% one-sided**. A strategy that never
loses across 20+ resolutions is either a broken resolver writing the same outcome twice, or a selection artefact; it is
not a real edge. Whoever owns the picks surface should read the committed report before any of those strategies is
promoted.

The job itself is correct: it produced the finding and committed the evidence. 0 `::error`, 0 tracebacks.
