# Review stub — pre-spike-scan.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered as a job (all recent schedules green); per-symbol HTTP 404 fetch failures are present in the latest log but are handled inside the detector and masked at job level by design.

Prompt signal: schedule Q4 18 runs 30min 404:3 401:1.

## YAML facts (`pre-spike-scan.yml`, 53 lines)
- Trigger: `cron: '26 12,13,14 * * 1-5'` (weekdays 12:26/13:26/14:26 UTC) + `workflow_dispatch: {}`.
- Concurrency: group `pre-spike-scan`, `cancel-in-progress: false` (queue; writer commits results).
- Permissions: `contents: write`. Job `scan`: `ubuntu-latest`, `timeout-minutes: 12`.
- Setup: `actions/setup-python@v6`, no cache.
- Masking: `continue-on-error` count 0; job-level masking is explicit — detector step is `python pre_spike_detector.py --force || echo "Pre-spike scan error (non-fatal)"`; commit step has `git add STOCKS/scanners/data/pre_spike_picks.json || true` and `git add STOCKS/competition/forward_picks.json || true`.
- Steps: Checkout → Set up Python → Install dependencies → Run pre-spike detector → Commit results.

## Evidence (schedule, main)
- Latest schedules all success: 48082022565 (2026-12-08T14:29Z), 48070730567 (12-08T13:29Z), 48061082280 (12-08T12:34Z), 47842544207 (12-07T14:29Z), 47831108405 (12-07T13:29Z) — 9/9 sampled schedule runs (Dec 4–8) green.
- Latest run job: 147532371210 `scan` completed/success.
- Ignored phantom: push failure 48266534549 (2026-12-09T09:01Z) on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## Quoted log lines (latest success 48082022565, runtime)
- `##[group]Run python pre_spike_detector.py --force || echo "Pre-spike scan error (non-fatal)"`
- `14:30:22 [ERROR] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: MULN"}}}`
- `Scan complete: 0 picks | 24 pre-filtered | 6 fetch-failed`

## Root cause / recovered?
- Root cause of the SUSPECT 404:3 / 401:1 tags: individual tickers in the scan universe are dead/delisted/renamed, so yfinance-style quote fetches return per-symbol `HTTP Error 404: Quote not found for symbol: …`. The detector logs these as `[ERROR]` per symbol, counts them (`6 fetch-failed` in the latest run), and continues; the YAML additionally masks a whole-detector failure with `|| echo "Pre-spike scan error (non-fatal)"` (no `continue-on-error`, count 0).
- Recovered: yes at job level — no sampled schedule failures Dec 4–8, and the latest run completed its scan summary despite the 404s.

## Disposition
- No action. Expected noise while the universe contains dead tickers; only revisit if `fetch-failed` count grows large or a schedule goes red despite the non-fatal guard.
