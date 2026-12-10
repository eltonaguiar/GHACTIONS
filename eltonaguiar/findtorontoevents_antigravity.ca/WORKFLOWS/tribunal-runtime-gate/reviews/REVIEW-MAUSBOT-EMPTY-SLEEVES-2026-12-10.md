# Tribunal Runtime Gate: empty sleeve list passes

Review-only; no workflow or application fix made. Reviewed 2026-12-10 UTC.

**Verdict: coverage gap.** The current successful run did execute the real
tribunal, but `--require-sleeves` accepts an empty list. Consequently a future
regression that removes all sleeve output can pass the gate, contrary to its
stated purpose of proving the sleeve gate produced output.

## Evidence

- [Run 48482826722, attempt 1](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48482826722),
  job 148934366806, PR event: succeeded on 2026-12-10 05:53 UTC in about
  54 seconds. Checkout used merge commit `66511d71fc5d6395233a9ae1c6d6d17f62049d26`.
  The run's concatenated `gh run view --log` lines 267-269 show a 28,878,457-byte
  live payload and `payload ok: picks 5 entries`. Lines 284-288 show
  `real run exit=0`, ledger `n_rows=3500`, `sleeves count=6 rankable=0
  flagged=6`, and `verdict: PASS`. This actual run was not empty.
- [Workflow lines 73-79](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/66511d71fc5d6395233a9ae1c6d6d17f62049d26/.github/workflows/tribunal-runtime-gate.yml#L73-L79)
  invoke `--require-sleeves` to prove sleeve output exists.
  [Assertion lines 123-137](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/66511d71fc5d6395233a9ae1c6d6d17f62049d26/tools/assert_tribunal_runs.py#L123-L137)
  check only that `sleeves` is a list and that rankable sleeves do not exceed
  the PF ceiling; they do not require any entries.
- Reproduced locally using the exact assertion source (blob
  `4387c51c88fa62a55af0cf6115b43466cf11f6c9`) with subprocess execution
  stubbed as successful and a synthetic valid ledger with 100 rows and
  `sleeves: []`. `check_tree(..., require_sleeves=True)` returned `True` and
  logged `sleeves count=0 rankable=0 flagged=0`. This is a focused unit
  reproduction, not evidence that the actual run produced an empty list.

## Recommended fix

Reject an empty sleeves list when `--require-sleeves` is set, and add a focused
regression test covering empty and non-empty output. Keep the existing PF
ceiling check. If empty sleeves are valid for some inputs, define and test an
explicit non-vacuous alternative contract instead.

## Scope and limits

No dependency installation occurs in this workflow; no pip-cache opportunity
was established. Checkout consumed approximately 28 seconds in this run, while
the tribunal took approximately 19 seconds; no performance fix is asserted
without more measurements. The newer run
[48483558011](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48483558011)
was in progress when checked at 05:58 UTC; its outcome was not inspected.
The six flagged sleeves are system output, not proof this gate failed: this
gate checks execution and the PF ceiling, not investment quality.
