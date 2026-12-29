# PR #2873 - fix(workflows): raise alpha-gainer-capture job cap and add step guards

Verdict: **MERGE (approve)** - the change is a measured, conventional fix for a silent-cancel defect; every number in the PR body re-derived from GitHub's own API and it holds. Residual risks listed below are not blockers.

Evidence date: 2026-12-28 21:30 EST (2026-12-29T02:30Z). Head `170dc732c72d`, base `main`, 2 files, +150 -2, mergeable UNKNOWN at review time (GitHub still computing; all checks green).

## What the PR changes (measured from `gh pr diff 2873`)

`.github/workflows/alpha-gainer-capture.yml`:
- job `timeout-minutes: 12` -> `25`
- `Set up Python` gains `timeout-minutes: 15`
- `Run Gainer Capture Strategy` gains `timeout-minutes: 8` and wraps `python alpha_engine/gainer_capture_strategy.py` in `timeout 420s`, with `set +e` / `rc=$?` / `-eq 124 -> ::warning` / otherwise `exit "$rc"`.

New `tests/test_alpha_gainer_capture_step_budget.py` (132 lines): 5 structural assertions + 2 behavioural ones that run the guard idiom through `bash -e`.

## Evidence re-derived (runs' own jobs endpoint, not the PR text)

`repos/.../actions/runs/<id>/jobs` gives step timestamps:
- run `52376728339` (2026-12-28T20:14Z): job cancelled 20:14:36 -> 20:26:39 (12m03s). `Set up Python` 20:14:51 -> 20:25:35 = **10m44s**, then `Cache pip wheels` cancelled, and steps 5-8 `Install dependencies` / `Run Gainer Capture Strategy` / `Commit` / `Push with retry` all **skipped**. Conclusion `cancelled`, not `failure`.
- run `52397007402` (2026-12-28T22:14Z): job cancelled 22:15:11 -> 22:27:13. `Set up Python` 22:15:24 -> 22:25:43 = **10m19s**; the scan step itself succeeded (22:26:35 -> 22:26:51, 16s) and the push succeeded; cancellation landed in `Post Cache pip wheels`.
- healthy run `52391689377` (21:42Z): whole job success in **2m30s**, `Set up Python` 46s.

So the PR's core claim is confirmed by the platform's own records: a job that hits its own `timeout-minutes` is recorded `cancelled` (the failure digest filters on failure), and the two slow runs had setup-python alone consume 86-89% of the 12-minute budget. The fix targets exactly that step plus the scan step.

## Guard idiom matches existing repo convention

`proven-strategies-scanner.yml` (5 guarded steps) and `analyst-tracker.yml` (1) already use the identical shape on main: `set +e`, `timeout Ns python ...`, `rc=$?`, `if [ "$rc" -eq 124 ]` -> `::warning`, `else exit "$rc"`. This PR copies it rather than inventing one.

## Test verification (this host)

Copied the PR head's two files into a scratch tree and ran `pytest tests/test_alpha_gainer_capture_step_budget.py` with Python 3.14:
- against the PR's workflow: 5 structural tests pass.
- negative control, workflow reverted to main: all 5 structural tests fail (job cap 12 < 18, no step caps, no `set +e`, no `timeout Ns`, no rc capture). The tests do catch the defect they target.
- the 2 behavioural tests do not reproduce on this Windows/MSYS host: MSYS bash here returns `$?` = 0 after `set +e` (`set +e; false; echo $?` prints 0), so the guard's rc branch never sees the real code. That is a host bash quirk, not a test defect - the tests passed in the PR's ubuntu CI (`test (3.12, shard 1/3|2/3|3/3)` SUCCESS).

## Residual risks (noted, not blockers)

- Raising the cap to 25 with step caps 15 + 8 leaves ~2 min for install/commit/push in the worst case; `Install dependencies` (pip) and `Push with retry` still have no own cap, and run `51632259553` (2026-12-24) was cancelled inside the `Push with retry` step (job 17:14:12 -> 17:26:16Z, 12m04s; steps 1-7 success, step 8 cancelled). A pathological cold-cache install could still squeeze the push.
- The slow setup-python is an upstream runner/network condition; the caps make the failure visible and bounded, they don't make it fast.
- `timeout 420s` under an 8-minute step cap leaves 60s of shell overhead margin - deliberate and fine.

## Not done

- Did not merge the PR (not this seat's).
- Did not trigger the modified workflow to watch a live run: it is schedule-only on `main`, and the PR branch is not where the schedule fires.
- Did not review the other Dependabot PRs this tick.
