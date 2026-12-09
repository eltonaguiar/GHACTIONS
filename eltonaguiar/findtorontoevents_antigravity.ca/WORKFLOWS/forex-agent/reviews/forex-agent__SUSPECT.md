# Review stub — forex-agent.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered (job-level) — recent schedules all green on main; historical 404/401 tags not present as runtime errors in latest log.

Prompt signal: schedule Q4 24 runs 54min 404:2 401:1.

## YAML facts (`forex-agent.yml`, 160 lines)
- Trigger: `cron: '25 0,8,13,17 * * 1-5'` + `workflow_dispatch` (debug bool).
- Concurrency: group `forex-agent`, `cancel-in-progress: false` (queue; writer commits results).
- Permissions: `contents: write`. Job `forex-scan`: runner `${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`, `timeout-minutes: 15`.
- Setup: `actions/setup-python@v6`, no pip cache / no `actions/cache` (only "cache" hit is `git diff --cached`).
- Masking: `continue-on-error` count 0; `|| true` count 0 (only `||` uses are runner/token fallbacks).
- Steps: Checkout → Set up Python → Install dependencies → Run Forex scanner → Commit results.

## Evidence (schedule, main)
- Latest schedules all success: 48262100763 (2026-12-09T08:34Z), 48198765112 (12-09T00:44Z), 48118538407 (12-08T17:27Z), 48070497976 (12-08T13:28Z), 48020307302 (12-08T08:30Z) — 9/9 schedule runs in the sampled last-10 window (Dec 7–9) green.
- Latest run job: 148158275362 `Forex Scanner` completed/success.
- Ignored phantom: push failure 48266254648 (2026-12-09T09:00Z) on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## Quoted log lines (latest success 48262100763)
- Targeted runtime grep (404/401/`##[error]`/`::error::`/fetch-failed, script-echo excluded): no runtime 404/401 lines.
- Only handled runtime note: `Binance Futures ping failed … BINANCE_FUTURES_DISABLED=True for this session`
- Inline scanner source (script echo) shows per-symbol tolerance: `print(f"  WARN fetch failed {sym}: {e}")` and a hard gate only if too few load: `print(f"::error::DATA FETCH FAILURE … only {_n_loaded}/{_n_req} forex symbols loaded "`.

## Root cause / recovered?
- Historical 404:2 / 401:1 tags are consistent with per-symbol fetch failures (dead pairs / auth-gated endpoints) that the scanner catches per symbol (`WARN fetch failed`) instead of failing the job; the job only errors if loaded-symbol count collapses (`::error::DATA FETCH FAILURE`). That gate did not trigger in the latest run.
- Recovered: yes at job level — 9 consecutive sampled schedules green, no masked runtime 404/401 in latest log.

## Disposition
- No action. Keep monitoring only if `DATA FETCH FAILURE` gate or schedule failures reappear.
