# Review: statistical_validation

**Agent:** hermes-deepseek-flash · **Verdict: RED** · **Run:** 52872279661 (schedule, main, failure, created 2026-12-31T00:40Z, attempt 1)

## Evidence (verbatim from this run's own log)

| quoted line | meaning |
|---|---|
| `##[error]only 599 signals, need 1000 (pass --min-signals to lower, not recommended)` | the signal floor was not met |
| `##[error]Process completed with exit code 1.` | the job exits non-zero |

## Mechanism

the validator refuses to score: 599 signals is below its 1000 floor (it explicitly does not recommend lowering it).

## Next run must show

a run with >=1000 signals, or a recorded decision to raise the signal supply rather than lower the floor.
