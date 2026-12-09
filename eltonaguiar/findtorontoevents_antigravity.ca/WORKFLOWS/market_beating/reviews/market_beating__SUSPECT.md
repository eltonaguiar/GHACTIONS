# Review stub — market_beating.yml

**Status:** SUSPECT — reviewed. **Verdict:** Real root cause identified (ubuntu-26.04 / Python 3.14 breaks pinned numpy/pandas build) and **fixed by pinning `ubuntu-24.04`**; current schedules green.

## Trigger / config
- Triggers: `schedule` every 2h (cron `45 */2 * * *`), `push` (main, paths), `workflow_dispatch`.
- Job `market-beating`: **`runs-on: ${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-24.04' }}`** (pinned), `timeout-minutes: 30`. Permissions `contents: write`, `actions: read`. Concurrency per-ref, cancel-in-progress false. Pip cache used.
- Steps: install `-r requirements.txt` (numpy==1.26.2, pandas==2.1.4) → run `market_beating_bot.py` → commit via safe_push.

## Signal
- ~100 runs, ~3.1 min avg. Flagged `timeout:30`.

## Evidence
- **Failing step** (scheduled run 42185852474, 11/06 08:11): `Install dependencies` failed with `Encountered error while generating package metadata` / pip error on **pandas** (numpy/pandas source compile attempt). 53 historical scheduled failures.
- The YAML comment pins the root cause: ubuntu-latest resolved to 26.04 whose system Python 3.14 has no cp314 wheels for the pinned numpy/pandas, so pip compiled pandas from source and died (`_PyLong_AsByteArray` 5-vs-6 args). `ubuntu-24.04` ships Python 3.12 → wheels available.
- Recent schedules all success (12/09 00:55, 02:49, 04:51, 06:58, 08:50).

## Root cause
- Runner-image drift (`ubuntu-latest` → 26.04 / Py3.14) incompatible with pinned numpy/pandas. Confidence: high — explicit in-file comment + matching pip metadata build error in the log.

## Recovered?
- Yes — the runner pin is already in the workflow. No action.

## Note
- Revisit the pin when the numpy/pandas pins move to versions with cp314 wheels; until then keep `ubuntu-24.04`.
