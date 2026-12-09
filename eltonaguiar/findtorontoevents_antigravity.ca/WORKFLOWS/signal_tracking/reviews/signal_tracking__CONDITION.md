# Review Stub — signal_tracking.yml (CONDITION)

**Workflow:** `signal_tracking.yml` — "Signal Tracking & Validation - Beat the Market"
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca
**Review date:** 2026-12-09
**Severity class:** CONDITION
**Flagged signature:** `timeout:33 rate_limited:11` (of ~104 window runs)
**Classification:** RECOVERED

## Evidence

- **Recent runs (schedule):** last 10 schedule runs all `success` (48263440550, 48247243254, 48230655601, 48215169241, ... latest 2026-12-09T08:45Z).
- **Failing schedule runs in last ~400:** 54 — all clustered on **2026-11-06** (42199468113, 42184936288, 42172070062, ...). None since.

## Log signature (run 42199468113, job `track-and-validate`)

```
pandas/_libs/tslibs/base.cpython-314-x86_64-linux-gnu.so.p/...error: too few arguments to function _PyLong_
ninja: build stopped: subcommand failed.
error: metadata-generation-failed
```

A **pandas source-build failure running Python 3.14** (`cpython-314`) during `pip install` — toolchain incompatibility, not a workflow timeout or API rate-limit. Resolved when the environment/python version changed (later runs green). The `timeout:33`/`rate_limited:11` labels do not match this evidence.

## YAML configuration

- **Triggers:** schedule `35 */2 * * *`; `workflow_dispatch`.
- **Permissions:** `contents: write`.
- **Concurrency:** group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`.
- **Job timeout:** `timeout-minutes: 30`.
- **Steps:** checkout, setup-python, cache pip, install deps, run signal tracking/validation, generate market-beating report, upload artifact, commit tracking data, summary.

## Assessment

- **Signature real?** The historical failure was a real **environment build failure** (pandas/py3.14), now resolved by the environment. Not a timeout/rate-limit. No recurrence since 2026-11-06.
- **Current state:** green.
- **Disposition:** keep. No action required. If py3.14 build issues resurface, pin Python to 3.11.
