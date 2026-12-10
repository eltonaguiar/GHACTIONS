# `Pick Data Quality Gate`: a crash and a verdict were the same thing - and the fix that made it worse before it helped

## State before

The gate is deliberately non-blocking: measured `missing_provenance_pct 90.6` against a `30.0` cap, so enforcing it would
red the scheduled run every day. `PICK_QUALITY_ENFORCE=1` flips that when the baseline is fixed, and the report step
annotates the verdict.

But the step carried `continue-on-error: true`, so two different events looked identical: the gate **ran and said FAIL**,
or the gate **crashed and said nothing**. Both green, both `rc=1` in `$GITHUB_OUTPUT`.

## Fix, attempt 1 - which made it worse

PR #1900 removed `continue-on-error` and captured the status:

```bash
python tools/pick_data_quality_gate.py > /tmp/pdq.log 2>&1
rc=$?
```

Actions runs steps as **`bash -e {0}`**. The gate exits 1 on its normal FAIL verdict, so `-e` aborted the script **before
`rc` was assigned**; the run went red, `cat` never ran, and the `::error` branch never executed. Run
**`48479747827`** shows exactly that: step failed, no output, no annotation.

**Why my local test missed it:** I ran the extracted block with plain `bash`. The difference between `bash x.sh` and
`bash -e x.sh` is the entire bug.

## Fix, attempt 2 - PR #1902

```bash
rc=0
python tools/pick_data_quality_gate.py > /tmp/pdq.log 2>&1 || rc=$?
cat /tmp/pdq.log
echo "rc=$rc" >> "$GITHUB_OUTPUT"
if ! grep -q '"checks"' /tmp/pdq.log; then
  echo "::error title=pick-data-quality-gate::the gate produced no verdict (rc=$rc) - it crashed instead of reporting"
  exit 1
fi
```

`|| rc=$?` keeps the command non-failing. The `"checks"` array in the JSON report is the marker of "the gate did its
job": present -> the verdict stands and stays non-blocking; absent -> the gate never got that far, and that fails.

## Verified

Under `bash -e`, three stub gate shapes:

| stub | step exit | `rc` |
|---|---|---|
| JSON + `checks`, exit 1 (FAIL) | **0** | `rc=1` |
| JSON + `checks`, exit 0 (PASS) | 0 | `rc=0` |
| traceback, no JSON | **1** + `::error ... produced no verdict` | `rc=1` |

On `main`, run **`48480257720`**: success, `"passed": false`, and the report step emitted
`##[error]gate reported FAIL (rc=1) - see the job summary. Report-only until PICK_QUALITY_ENFORCE=1.`

## The principle, now four times over

A gate must distinguish **"I checked, the answer is no"** from **"I could not check"**:

| workflow | how it failed to distinguish |
|---|---|
| `A/B Analysis` (cot_step7) | module had no `sys.exit` at all - FAIL printed, returned 0 |
| `Meta-Strategy` (autopoietic_monitor) | same: zero `sys.exit` calls in 26 KB |
| four `Deploy *` verifiers | printed status codes, exited 0 |
| `Pick Data Quality Gate` | `continue-on-error` erased the difference |

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings | 6 | **5** |
| blocking violations | 13 | **12** |
| aggregate score | 97.7 | **97.8** |

## Note on the annotation style

The report step emits `::error` inside a green job (by design, report-only). It reads oddly in the UI - an error badge on
a passing run - but it is the only way to surface the verdict without enforcing it, and `PICK_QUALITY_ENFORCE` converts
it to a real failure when the baseline is ready.

## Still open

`Meta-Strategy Permutation Engine`'s full pipeline has not been observed running. At 05:25Z the `05:56Z` fire had not
happened; the next opportunity after that is 11:56Z.
