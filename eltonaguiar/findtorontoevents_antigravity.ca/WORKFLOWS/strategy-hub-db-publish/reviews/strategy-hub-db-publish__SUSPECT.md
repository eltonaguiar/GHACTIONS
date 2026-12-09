# Review stub - strategy-hub-db-publish.yml

**Status:** SUSPECT (corpus 404:10). **Verdict:** Latest schedules green, publish + page refresh succeed in ~100s; no failure-conclusion schedule run in last-20 failure window. Corpus 404s most plausibly from the non-gating yfinance sensor step, which is warning-masked by design.

## Trigger / config (local YAML)
- Cron: `25 * * * *` hourly, `workflow_dispatch`. No push trigger (by design, avoids self-retrigger from its `[skip ci]` page commit).
- Concurrency: group `strategy-hub-db-publish`, `cancel-in-progress: false`, no `queue:`.
- Job `publish`: `ubuntu-latest`, `timeout-minutes: 15`, `contents: write`, python 3.11 (no pip cache), `continue-on-error` count 0 in YAML (two hits in comments re: masking policy) - failures instead converted to `::warning::` annotations in shell.
- Steps: checkout (default token, no GH_PAT override) -> pip pymysql -> `Measure pre-registered forward tests` (`tools/hub_prereg_forward.py --publish-db`, pandas+yfinance, `if ! ... ::warning::forward measure failed`) -> `Publish closed trades and open picks` (`tools/strategy_hub.py --publish-db --db-only`, STRICT - the real gate, `set -o pipefail`) -> `Refresh realized vs expected page` (`tools/hub_forward_progress.py`, warning-gated) -> commit page via `safe_commit_push.sh` MAX_TOTAL_SECONDS=480 pending with `|| ::warning::push blocked` if git status shows changes.

## Signal (given + live)
- Corpus Q2: schedule 119 runs / 235min, 404:10.
- Latest 5: schedule success 48272190098 (2026-12-09T09:34:46Z main), 48262159085, 48253040216, 48246121838; push failure 48266061569 on `fix/ml-retrain-requirements-pin` = known 0-job phantom, ignored (1-line note). Failure-list query (per_page=20, status=failure) returns ONLY that phantom - no schedule/push failure on main in window.

## Evidence
- Latest run 48272190098 job 148192593634 success, log `probe/shub_latest.log` (582 lines, 09:34:50Z->09:36:28Z): error grep first 15 = false positives only (`40470/53250` files updating; YAML `::warning::` echo lines). No `##[error]`, Traceback, OperationalError, 401, or real HTTP 404.
- Publish step actually executed: `attached measured trades to 16 row(s) that reported n=0`, `multiplicity: 237 hypothesis row(s), hurdle t>=3.31`, `WARNING: 3672 trade(s) carry no tier and no backtest shape; left null (examples: cot_extreme_fade/?, ...)`, `forward ledger H-119 -> crypto_rsi5070_us: n=439 mean=+0.177% status=OBSERVE (...)`.

## Root cause
- 404 tail (unreproduced in latest, inference from design): the only network-price step is the sensor `hub_prereg_forward.py` (yfinance). Delisted/renamed tickers or Yahoo endpoint changes produce HTTP 404s there; YAML deliberately downgrades that to `::warning::forward measure failed` ("closed forward trades stay stale this run, the DB publish below still runs") so corpus tags the log text (404:10) while conclusion stays green - i.e. 404s are likely already-handled data gaps, not publish failures. The strict gate (`strategy_hub.py --publish-db --db-only`, DB creds via `DB_PASSWORDS_JSON` secret) shows no error in latest run.
- Data-quality note (not failure): 3672 trades with no tier/backtest-shape left null each run - benign warning, but it inflates corpus error-line counts.

## Recovered?
- Yes for sampled window: publish gate, page refresh, and commit all green; no schedule failure to recover from. 404 exposure remains only as stale-forward-trades risk in the sensor step.

## Disposition + draft fix
- SUSPECT/watch. Draft: (a) in `hub_prereg_forward.py`, log 404 tickers once at WARN with ticker name (not raw HTTP error per row) and treat >X% missing as step failure so stale-forward silently persisting is visible; (b) consider alerting if `forward measure failed` warning fires >3 consecutive hourly runs (currently invisible in green runs); (c) no timeout/concurrency change needed - 15-min cap vs ~100s healthy runtime is ample headroom.
