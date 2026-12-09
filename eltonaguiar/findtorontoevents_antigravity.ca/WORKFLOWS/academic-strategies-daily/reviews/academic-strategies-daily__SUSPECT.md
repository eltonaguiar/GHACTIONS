# Review stub — academic-strategies-daily.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered as a job (all recent schedules green), but masked runtime fetch failures persist in the latest log (Binance 451s, tolerated by the emitter) — SUSPECT stays for masking/data-quality, not for job failure.

Prompt signal: schedule Q4 8 runs 48min 404:2 db_error:1.

## YAML facts (`academic-strategies-daily.yml`, 165 lines)
- Trigger: `cron: "11 13 * * *"` (daily 13:11 UTC) + `workflow_dispatch`.
- Concurrency: group `academic-strategies-daily`, `cancel-in-progress: false`.
- Permissions: `contents: write`. Job `emit-academic-picks`: runner `${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`, `timeout-minutes: 25`.
- Setup: `actions/setup-python@v6` with `cache: "pip"` (only pip cache among the six reviewed).
- Masking: `continue-on-error` count 0; `|| true` count 0. Masking lives in-step: `pip install yfinance ccxt || echo "::warning::pip install failed — later steps may misbehave"` and `tail -40 /tmp/emit.log 2>/dev/null || echo "(no emit log)"`.
- Steps: Checkout → Set up Python → Install dependencies → Run priority_picks_emitter → Merge into active_picks.json → Commit JSON updates → Summary.

## Evidence (schedule, main)
- Latest schedules all success: 48068495132 (2026-12-08T13:17Z), 47829237073 (12-07T13:19Z), 47653825376 (12-06T13:14Z), 47523915902 (12-05T13:14Z), 47342354766 (12-04T13:17Z) — 9/9 sampled schedule runs (Nov 30–Dec 8) green.
- Latest run job: 147484726897 `emit-academic-picks` completed/success.
- Ignored phantom: push failure 48266543530 (2026-12-09T09:01Z) on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## Quoted log lines (latest success 48068495132, runtime)
- `[paper_trading] Failed to fetch https://api.binance.com/api/v3/klines: 451 Client Error:  for url: https://api.binance.com/api/v3/klines?symbol=BTCUSDT&…`
- Same 451 pattern repeated for `api1.binance.com` and for ETHUSDT / SOLUSDT etc. (alternating hosts, roughly every 5s) — per-fetch failures tolerated inside the emitter; the job still succeeded and committed.
- No runtime 404 / db_error / `##[error]` lines in the targeted grep of this run.

## Root cause / recovered?
- Job-level: recovered — 9 consecutive sampled schedules green with a 25-min timeout that is not being hit.
- Signal-level: the historical 404:2 / db_error:1 tags do not appear in the latest log; the current masked error class is repeated Binance klines `451 Client Error` fetch failures swallowed by `paper_trading`/emitter code (script-level tolerance, not YAML `continue-on-error`, which is 0). Any academic strategies depending on those klines are running degraded/empty for crypto inputs while the job reports green.

## Disposition
- No job fix needed. Flag as masked data-quality issue: replace/geo-unblock the Binance klines endpoint (or drop those inputs explicitly) so green stops hiding 451 fetch failures. Read-only review — no change made.
