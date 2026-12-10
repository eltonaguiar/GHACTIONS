# masking-policy-lint review — 2026-12-10

**Verdict: actionable false-negative risk; review only, no workflow fix.**

## Latest run observed

- [Run 48437918856, attempt 1](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48437918856), [job 148781546481](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48437918856/job/148781546481): pull request, `success`, started 2026-12-10 00:14:28 UTC, updated 00:15:03 UTC; PR head `7c9d543db0da34815934cf511c018c5431f12776`.
- In the `gh run view --log` output, lines 252–263 show the linter running with `--fail-on-new` and reporting `69 workflows with continue-on-error; 27 silent (27 baselined, 0 NEW)`. This is not a claim that the 27 baselined workflows are healthy.
- Checkout occupied approximately 26 seconds (job steps 00:14:33–00:14:59); the lint step took under one second. PyYAML 6.0.4 was installed from the package index, without a configured pip cache (log lines 246–251). Cache savings here would be small relative to checkout; sparse checkout could be evaluated but must retain all inputs needed by the linter.

## Finding

The [linter implementation](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/7c9d543db0da34815934cf511c018c5431f12776/scripts/lint_workflow_masking.py#L36-L58) counts exact strings across an entire file, then treats **any** `::warning` text in that file as sufficient. A warning in a comment or unrelated step can therefore conceal a new silently masked failure. It also recognizes only literal `true` and `True`; a YAML boolean written `TRUE` is missed. Existing baseline/approval is workflow-wide, not per step.

An isolated synthetic test against that version of the script, with an empty manifest, produced:

| Input | Exit | Report |
|---|---:|---|
| `continue-on-error: true`, no warning | 1 | one new silent masker |
| same step plus a comment containing `::warning` | 0 | zero new silent maskers |
| `continue-on-error: TRUE`, no warning | 0 | zero workflows with continue-on-error |

These are reproducible limitations of the gate, not evidence that the observed PR introduced a production failure. The green run proves this scanner completed and reported zero **new items under its current heuristic**, not that all masked failures are surfaced.

## Recommended follow-up

Parse YAML structurally, recognize boolean and expression variants, and check each masked step against a reachable failure-handling or warning path; scope baselines to the specific step and add regression cases for comments, unrelated warnings, uppercase booleans and baselined workflows receiving a new masker. Validate the rule against intentional retries and conditional handlers to avoid blocking correct workflows.

## Redacted log excerpt

Only the non-sensitive diagnostic is reproduced; line numbers refer to the full 297-line `gh run view --log` output for the run and job above:

```text
252  Run python scripts/lint_workflow_masking.py --fail-on-new
263  [masking-lint] 69 workflows with continue-on-error; 27 silent (27 baselined, 0 NEW)
```
