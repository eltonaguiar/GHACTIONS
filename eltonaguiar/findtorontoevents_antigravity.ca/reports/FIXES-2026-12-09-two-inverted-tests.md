# Fix record — two inverted tests on main, 2026-12-09

Protocol step 6: one markdown per fix, with the validating run id and what the next run must show.

## FIX 1 — `tests/test_workflow_pythonpath.py` (landed `87669c43`)

**Broke:** main red on `test_real_repository_guard_fails_when_pythonpath_is_stripped`
(run 48217150313, 3.11 + 3.12):
```
E AssertionError: repo-package-as-script guard: 1 invocation(s) checked, 0 violation(s)
E assert 0 == 1
```
**Mechanism:** the test copied the real `signal_aggregator/send_health_score.py` and required the
guard to flag it. That file was fixed, so the copy is no longer an offender and the test failed
*because the repo improved*. It was also the top PR failure (5 of 8 sampled).

**Change:** synthesise the offender in the test instead of copying a live file. Verified against the
real `tools/check_workflow_pythonpath.py`: stripped PYTHONPATH -> rc 1 with a violation;
with PYTHONPATH -> rc 0.

**Validation:** run **48223273818** on main (head `9eb6bd14`, which contains the fix — compare
reports 2 ahead / 0 behind). The run failed, but **exactly one** test failed and it was **not** this
one: `test_real_repository_guard_fails_when_pythonpath_is_stripped` is absent from the failure list.
**Failure gone.** ✔

## FIX 2 — `tests/test_panel_freshness_gate.py` (landed `2c17fcad`)

**Broke:** the single remaining red in the same run:
```
FAILED tests/test_panel_freshness_gate.py::test_workflow_publishes_the_table_and_fails_the_run
E AssertionError: a refusing regen must exit non-zero after the incident is committed
E assert []
```
**Mechanism:** the workflow is correct. `strategy-exploration.yml` renamed its verdict step from
"Fail the run" to "Run-level verdict (panel freshness, benchmark window, hub regenerated)" (L212)
and it still does `if [ "${{ steps.gate.outputs.freshness_ok }}" != "true" ]; then ... exit 1`
(L215-217). The test grepped for the old phrase in the step **name**, found no step, and asserted an
empty list. A name is not the contract; the non-zero exit is.

**Change:** select the step by `steps.gate.outputs.freshness_ok` in its run body, then assert
`exit 1` and the output test are present.

**Verified by executing both predicates against the live YAML:**
```
new selector -> 1 step  ("Run-level verdict (panel freshness, benchmark window, hub regenerated)")
                has 'exit 1': True
                tests the gate output: True
old selector -> 0 steps  <-- reproduces `assert []`
```

**Validation:** dispatched as run **48224807426** on main. **What the next run must show:** zero
FAILED tests. Until it reports, neither fix is "live and green" — the first is confirmed to have
removed its failure, the second is confirmed only at the predicate level.

## The distinction that matters

These two look alike and are opposite:

| test | was it a defect? | why |
|---|---|---|
| pythonpath guard | **yes** — stale premise | asserted the repo still contained a bug |
| panel freshness gate | **yes** — name-coupled selector | asserted a *step name*, not the exit behaviour |
| movies schedule / dead-endpoint | **no** | legitimate estate invariants; they pass on main and only fire on PRs that change the estate |

The first two should be fixed; the last two should not be "fixed", because they are how the repo
notices a workflow was retired or rescheduled without saying so.
