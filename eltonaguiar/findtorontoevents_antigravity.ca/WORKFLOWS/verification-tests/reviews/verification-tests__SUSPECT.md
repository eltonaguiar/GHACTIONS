# Review stub — verification-tests.yml (SUSPECT) [display name: Consistency Guards]

- **Repo / path:** `.github/workflows/verification-tests.yml`
- **Prompt signature:** pull_request Q2, 371 runs, 647 min, `failed_step:4`
- **Trigger (YAML):** `pull_request` + `push` to `main` (both path-filtered to guard files/tools/tests/docs) + `workflow_dispatch`
- **Concurrency:** group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`
- **Timeout:** 10 min (job `consistency-guards`)
- **Cache:** none (setup-python, no `cache:`)
- **continue-on-error:** 2 steps (`Run the consistency guards`, `Measure the test tree`) — both captured to outputs and re-decided by final `Verdict` step (`if: always()`), so masking is by design and gating is preserved.

## Latest-run evidence
| Run ID | Event | Branch | Conclusion | Created (UTC) |
|---|---|---|---|---|
| 48277590672 | push | main | success | 2026-12-09T10:05:59Z |
| 48275134401 | pull_request | fix/gha-fail19-defects-20261209 | success | 2026-12-09T09:51:49Z |
| 48271142127 | push | main | success | 2026-12-09T09:25:20Z |

Latest failing PR run: **48004553020** (2026-12-08T06:43:19Z, branch `fix/push-backoff-floor-and-queued-run-evidence`), job `Consistency guards` (147267521701) `failure` at `Verdict` step (steps 1–7 incl. guards+scope = success under continue-on-error; bottom-line verdict re-fails). Green 48277590672: `consistency guards exit code: 0`, no failed steps, no scope-INCOMPLETE warning emitted.

Quoted errors (`verification-tests_48004553020.log`):
```
FAILED tests/test_push_with_cadence_backoff.py::test_forced_race_retries_with_new_policy_and_wins - AssertionError: Push attempt 1/4: re-fetching and re-merging origin/1614/merge...
  fatal: couldn't find remote ref 1614/merge
##[warning]merge with origin/1614/merge failed on attempt 1
::error title=push-merge-failed::could not merge origin/1614/merge after 4 attempts; push never got a clean tree
tests/test_push_with_cadence_backoff.py:166: AssertionError
```

## Root cause / status
**RECOVERED + gate working as intended.** (1) Historical `failed_step:4` (= user step 4 `Install test dependencies`, per YAML comments runs 45784643687 `numpy missing, 52 errors` / 45785119749 `yfinance missing`) was fixed by installing full `requirements.txt` instead of one dep at a time. (2) Latest red 48004553020 is a *real test failure* on its PR branch (`test_push_with_cadence_backoff` fixture remote ref `1614/merge` absent), correctly surfaced by Verdict — not infra. Main/PR green again 2026-12-09.

## Disposition + draft fix
- **Disposition:** SUSPECT → CLOSED. No masking found (continue-on-error is recaptured; scope rc only warns).
- **Draft fix (optional):** none required; if `test_forced_race_*` fixture flakes recur, seed fixture ref `refs/remotes/origin/1614/merge` in tmp repo setup rather than touching workflow. Keep `Verdict` re-fail pattern.
