# A guard for the zero-job class, and the one dark workflow that was actually live

## 1. The class now has a detector that asks the API

`tools/check_zero_job_runs.py` + `.github/workflows/zero-job-run-guard.yml` (hourly, minute 23) in the FTE repo,
PR **#1858**, squash-merged; **run `48448867766` green on every step**.

The point is that a workflow file which cannot be parsed still produces a *run*: GitHub creates it, executes nothing, and
marks it `failure` with `total_count: 0` jobs. **No job log exists**, so log tails, `--log-failed` and the stored gzip
corpus all see nothing. Three workflows have already died this way (`money-ready-registry-gate`, `master-picks-health`,
`sign-coherence-gate`).

What the run printed:

```
self-test OK: zero-job failure flagged, ordinary failure not, cap honoured
scanned 300 runs; looked up jobs for 13 failures; zero-job runs: 0
Artifact zero-job-runs has been successfully uploaded! Final size is 204 bytes.
```

Exit codes are 0 clean / 1 findings / 2 could not evaluate, so an unreachable API cannot render as clean. The self-test
additionally proves the lookup cap is honoured - a cap that silently passed would be the same false gate this exists to
close.

**Honest limit:** the detector logic was exercised end to end here and in the workflow, but the CLI's own `gh` subprocess
path could not be run from a child Python on the authoring Windows host (`gh` resolves to a WindowsApps binary that
raises `WinError 5` when spawned from a child). The Linux runner does not share that constraint, which is why the run above
is the proof rather than my local invocation.

## 2. The dark-workflow gap is now 2 - and one of them was busy

The page listed 9-11 dark workflows. Comparing the live Actions inventory (436 workflows) against the corpus rows gives
**2**: the new guard (now captured) and `rapid-validation-CLAUDECODE_Feb152026.yml`.

That second one is the finding:

| fact | value |
|---|---|
| runs, all time | **1,207** |
| cron | `19 */4 * * *` (6/day) |
| last three runs | `48442889483` 00:47 success · `48397206772` 20:24 success · `48349179428` 16:27 success |
| corpus rows before today | **0** |

A workflow with 1,207 runs and no corpus row means every review on the published page was blind to it - including the
claim file `CLAIMS/rapid-validation-CLAUDECODE_Feb152026.json`, which was about *this* workflow and which had to be
deleted earlier today as a case-only duplicate.

Its own header says *"Rapid Validation Engine - Auto-run every 15 minutes"* while the cron is every **4 hours**. The comment
is stale; the schedule is not 15-minute. Captured as PROVISIONAL_GREEN - the run conclusion is all that is known, no log
was read - with that discrepancy recorded rather than smoothed over.

## 3. Corpus state after this change

- 459 rows (was 458): `zero-job-run-guard` GREEN_VERIFIED, `rapid-validation-CLAUDECODE_Feb152026` PROVISIONAL_GREEN.
- `check_state_parity` caught the first attempt: `::error::zero-job-run-guard: only in INDEX.json (unknown)` - the row
  existed in the index but not in `data/workflows.json`, which is exactly the drift that gate was built for. Regenerated.
- Gates after the fix: validate_corpus OK, 458 cross-checked / 22 baselined / 0 new contradictions across 459 page rows,
  state parity OK, 20/20 self-tests, report slugs OK.
- Both new rows carry a captured `workflow.yml` with sha256 and bytes; neither has a log yet, and neither claims one.
