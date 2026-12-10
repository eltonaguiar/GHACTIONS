# CI Tests review — 2026-12-10

Review only; no workflow fix is included. Workflow: `.github/workflows/ci-tests.yml`,
active; scheduled every four hours at minute 17, plus push, pull request and
manual dispatch. Configuration inspected at main commit
`c80957b8ab15071c256f4e768c8c6dacc54af0e9`.

## Verdict

The latest completed main run observed was **failure**, not the tracker's
GREEN_VERIFIED/STABLE verdict. The last scheduled run observed was successful,
but that success did not cover several optional contract and live-data tests.
The newest run observed was still in progress, so its outcome is unknown.

## Runs and redacted evidence

Line numbers below refer to the raw individual job log downloaded from the
GitHub Actions job log endpoint, not to the combined `gh run view` output.

- Main push [48448812746](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48448812746),
  commit `5e37c00b88754e9226512046cb0cca3032e98c40`, created 01:29 UTC,
  completed failure. Both Python 3.11 and 3.12 jobs failed the gating test step.
  The [3.11 job](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48448812746/job/148831644613)
  raw log lines 12218–12220 and 12329–12333 report:
  ```
  AssertionError: Workflow action pins below the fleet floor:
  .github/workflows/zero-job-run-guard.yml:49 pins actions/upload-artifact@v4 (floor v6)
  1 failed, 10740 passed, 472 skipped, 87 deselected, 2 xfailed, 1 xpassed
  ```
  [PR #1860](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1860)
  proposes changing that pin to v6. Its reported checks passed at review time,
  but it has no CI Tests check because its changed file is outside that
  workflow's PR path filter. The proposed change has not been validated by a
  completed CI Tests run on the PR and is not merged by this review.
- Scheduled [48442751350](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48442751350),
  commit `0b01e5e3fbd0ef9ae08d59300f7fb81e521a5611`, created 00:46 UTC,
  succeeded on both Python versions. The [3.11 job](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48442751350/job/148798444252)
  raw log line 14718 reports `10741 passed, 471 skipped, 87 deselected,
  2 xfailed, 1 xpassed`. Lines 14648–14650, 14652 and 14656 show skips:
  ```
  tests/test_audit_metric_invariants.py: dashboard_data.json missing
  tests/test_dashboard_payload_contract.py: dashboard_data.json missing
  tests/test_hf_pick_contracts.py: could not import 'pydantic'
  tests/test_pick_schema.py: could not import 'pydantic'
  tests/test_signal_spec.py: could not import 'pydantic'
  ```
  These are coverage limitations, not evidence that the skipped checks passed.
- [48453346741](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48453346741)
  was in progress on PR branch `fix/variation-portfolio-null-confidence`,
  commit `2c549f4a52acff0616335c62eff64c3d95a8121f`, when checked at
  approximately 02:08 UTC.

## Cache and performance

Scheduled 3.11 raw log lines 245–261 show a primary pip cache hit and restore;
line 17331 confirms no save was needed. The failed main 3.11 job lines
240–268 likewise show a cache hit and successful restore. These samples do not
show a cache failure. Scheduled jobs ran approximately 11 and 14 minutes
respectively, from GitHub job start to completion; the 3.11 gating suite
itself took 518.68 seconds. The matrix remains serial within each Python job.

## Actionable follow-up

1. Validate PR #1860's pin fix with a completed CI Tests run on the candidate
   and confirm a subsequent main run; do not infer recovery from unrelated green
   PR checks.
2. Decide which optional contract checks are required in CI. If required,
   install their declared dependencies (HF contracts specify
   `tools/requirements-hf-validation.txt`) in a dedicated or existing job and
   assert collection, rather than accepting silent skips. Separately provide a
   controlled dashboard-data fixture or explicitly document that live-data
   invariants require another gate.
3. Keep the existing known-drift quarantines visible and reconcile them; the
   scheduled success had 87 deselected cases and 471 skips. This count includes
   cases beyond the missing dependencies above and is not a failure count.

Source references: [`ci-tests.yml` at inspected commit](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c80957b8ab15071c256f4e768c8c6dacc54af0e9/.github/workflows/ci-tests.yml),
notably lines 103–110, 190–216 and 370–462;
[`test_hf_pick_contracts.py`](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c80957b8ab15071c256f4e768c8c6dacc54af0e9/tests/test_hf_pick_contracts.py#L13);
[`hf_pick_contracts.py`](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c80957b8ab15071c256f4e768c8c6dacc54af0e9/tools/hf_pick_contracts.py#L4).
