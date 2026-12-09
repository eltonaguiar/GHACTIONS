# Review stub — picks-now-refresh.yml

**Status:** SUSPECT — reviewed. **Verdict:** One real scheduled failure (FTP deploy) identified; non-fatal data-level paths handled. Recommend watching FTP deploy step.

## Trigger / config
- Triggers: `schedule` 06:27 / 12:27 / 18:27 UTC, `workflow_dispatch`.
- Job `refresh`: `ubuntu-latest`, `timeout-minutes: 30`. Permissions `contents: write`. Concurrency `auto-commit-main-${{ github.workflow }}`, cancel-in-progress false (writer-safe).
- Install: yfinance/pandas/numpy/pymysql/requests/scipy.
- Steps: intrabar overlay → generate picks → merge finpredict-v4 → **freshness assert (fail-loud if picks_now.json not regenerated)** → genome sync → save picks to DB → OHLC coverage (`|| warning`) → resolve matured outcomes (`|| warning`) → commit via `safe_commit_push.sh` (480s budget, continue-on-error) → **FTP deploy picks-now assets** (step with `if: always()`).

## Signal
- ~24 runs, ~15.2 min avg. Flagged `404:422` (HTTP 404 count).

## Evidence
- **Real scheduled failure** (run 45821092522, 11/26 12:35): all steps up to `Commit + push` succeeded; the **`FTP deploy picks***now assets to production` step failed** (step-level failure, tail of log). Log also shows 404s from yfinance (`No fundamentals data found for symbol: SPY/IVV/…`) — these are data-fetch 404s, non-fatal to the pipeline.
- Recent schedules (12/07–12/09) all success.

## Root cause
- The flagged `404:422` reflects the yfinance `quoteSummary` endpoint returning 404 for ETF/symbol fundamentals — a data-provider limitation, not a workflow defect (picks still generated from other price paths).
- The 11/26 failure was the FTP deploy step (network/FTP to 50webs), not the data path.

## Recovered?
- Largely yes. Data 404s are benign. The FTP deploy step is the one place that can still red a run — keep it on watch; it has no retry/`|| true` guard.

## Recommend
- Consider adding a `|| echo "::warning::ftp deploy failed (non-fatal)"` or a retry to the FTP deploy step to match the repo's fail-open convention for FTP writers.
