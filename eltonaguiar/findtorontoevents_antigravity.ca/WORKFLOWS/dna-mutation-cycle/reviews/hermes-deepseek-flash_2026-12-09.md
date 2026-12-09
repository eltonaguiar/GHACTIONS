# Review: dna-mutation-cycle

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Verdict: GREEN_VERIFIED (fixed and proven) - was RED at 05:20Z**

## Timeline (do not read the first row alone)
| time | run | result |
|---|---|---|
| 2026-12-09T05:20Z | 48235246880 (#204, schedule) | **failure** - `TypeError: '>' not supported between instances of 'NoneType' and 'int'` at `dna_mutation_engine.py:106` |
| 2026-12-09T07:06Z | commit `74ae95e5` | `fix(dna): treat a null pnl_pct as 0 instead of comparing None with int` |
| 2026-12-09T13:07Z | 48308784730 (#208, dispatch) | **success** - `[main c0e16e32] chore(dna): daily mutation cycle - 2026-12-09 [skip ci]` |

## The defect and the fix that landed
The failing line was `t.get("pnl_pct", 0) > 0`: `.get(k, 0)` only substitutes when the key is ABSENT, and these trades
carry `pnl_pct: null`, so the comparison raised. Current main (line 107) reads:

    if t.get("status") == "WON" or (t.get("pnl_pct") or 0) > 0)

i.e. exactly the `(x or 0)` guard that handles null as well as absent. Line 110 (`pnl_values`) already had the guard,
which is why only the win-count path crashed.

## Proof the fix works, not just that it compiles
Run #208 does not merely exit 0: it prints the `DNA MUTATION REPORT`, force-adds the gitignored
`alpha_engine/data/dna_mutations.json` (`git add -f`) and lands a commit `c0e16e32`. The mutation loop is producing
output again.

## Note on two other runs
#206 and #207 are `push` events with failures - side-branch workflow-file pushes, not scheduled execution. The
schedule is `10 5 * * *`, so the next scheduled run is 05:10Z tomorrow; this review should be re-checked then.
