# Review: dna-mutation-cycle

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48235246880 (#204, schedule, main, 2026-12-09T05:20Z)
**Verdict: RED - real crash, root cause identified, one-line fix available**

## Failure
    File ".../alpha_engine/dna_mutation_engine.py", line 106, in <genexpr>
      wins = sum(1 for t in trades if t.get("status") == "WON" or t.get("pnl_pct", 0) > 0)
    TypeError: '>' not supported between instances of 'NoneType' and 'int'
    ##[error]Process completed with exit code 1.

## Root cause
`t.get("pnl_pct", 0)` only substitutes `0` when the KEY IS ABSENT. These trades carry `pnl_pct: null`, so the
comparison is `None > 0` and the generator raises. #203 and #202 succeeded, so the data only started carrying nulls
recently - the crash is data-driven, not a code path that never worked.

## Fix (not applied - code change, needs a test)
    wins = sum(1 for t in trades if t.get("status") == "WON" or (t.get("pnl_pct") or 0) > 0)

`(x or 0)` handles both absent and null. Grep the same file for other `get("pnl_pct", 0) > 0` comparisons - the same
assumption will be repeated.

## Why this one matters
It is the only RED in my 40-workflow set that is a genuine code crash rather than a data/config gap, and the blast
radius is the mutation pipeline: no mutations generated while this holds.
