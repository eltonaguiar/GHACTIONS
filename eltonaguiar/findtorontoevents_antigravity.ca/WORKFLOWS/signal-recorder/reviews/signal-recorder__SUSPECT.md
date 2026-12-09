# Review stub — signal-recorder.yml (SUSPECT)

- **Repo / path:** `.github/workflows/signal-recorder.yml`
- **Prompt signature:** schedule Q2, 202 runs, 749 min, `failed_step:2`
- **Trigger (YAML):** schedule `33 * * * *` (hourly) + `3 4 * * *` (nightly combo gate) + `workflow_dispatch`
- **Concurrency:** group `signal-recorder-scan`, `cancel-in-progress: false`
- **Timeout:** 30 min (job `record-signals`)
- **Cache:** `pip` via `actions/setup-python@v6`
- **continue-on-error:** 0 steps

## Latest-run evidence (main only)
| Run ID | Event | Conclusion | Created (UTC) |
|---|---|---|---|
| 48273443980 | schedule | success | 2026-12-09T09:42:05Z |
| 48263467990 | schedule | success | 2026-12-09T08:42:46Z |
| 48254250874 | schedule | success | 2026-12-09T07:42:19Z |

Note (ignored per brief): 48266372265 push `failure` on `fix/ml-retrain-requirements-pin` = known 0-job conflict-marker phantom.

Latest failing main schedule run: **47499974920** (2026-12-05T08:36:25Z), job `record-signals` (145611556876) `failure` at step 2 `Run actions/checkout@v6`; steps 3–12 `skipped`.

Quoted errors (`signal-recorder_47499974920.log`, first lines):
```
##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled
The process '/usr/bin/git' failed with exit code 128
```
(repeated ×3 checkout attempts)

Latest green run 48273443980: no failed steps, no `Traceback`/`ModuleNotFound`/`##[error]`; only non-fatal in-script `fetch_price(...): ALL sources failed` ×18 (Forward-test tracker step, still exits 0).

## Root cause / status
**RECOVERED (transient checkout auth/network).** `failed_step:2` matches checkout exactly. Token is `${{ secrets.GH_PAT || github.token }}`; `could not read Username` = credential prompt disabled during git fetch (PAT/token not supplied/accepted at that moment), not a code failure. Main schedule runs are green again 2026-12-09 — no recurrence in latest 30 main runs sampled.

## Disposition + draft fix
- **Disposition:** SUSPECT → CLOSED-WATCH. No YAML change required now.
- **Draft fix if recurs:** add checkout retry (`nick-fields/retry` or looped `actions/checkout` won't help — add `git fetch` retry step), verify `GH_PAT` not expired/rotated 2026-12-05, consider `fetch-depth: 1`. Do not add `continue-on-error` to checkout (would mask lost runs).
