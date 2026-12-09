# Review stub - obi-snapshot.yml

**Status:** SUSPECT (corpus timeout:4, failed_step:1). **Verdict:** Latest schedules green and fast (fetch ~9s for 20 symbols); timeout tail not reproduced - plausible only under slow/hanging exchange APIs inside the 10-min cap. Dec-5 failures were checkout auth, since recovered.

## Trigger / config (local YAML)
- Cron: `39 * * * *` hourly, `workflow_dispatch`.
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`, no `queue:` (YAML comment documents pending single-replace drop, accepted).
- Job `snapshot`: `timeout-minutes: 10`, `contents: write`, python 3.12, no pip cache (`pip install requests numpy` inline), `continue-on-error` count 0 (cache_hits in file = `fetch_and_cache_obi` name / orderbook_cache path, not an actions/cache).
- Steps: checkout (`GH_PAT || github.token`) -> setup-python -> inline `python -c` calling `fetch_and_cache_obi(CRYPTO_PAIRS[:20])` from `ml_crypto_predictor.enhanced_models.orderbook_fetcher` -> `safe_commit_push.sh` on `orderbook_cache/`.

## Signal (given + live)
- Corpus Q2: schedule 194 runs / 277min, timeout:4, failed_step:1.
- Latest 5: schedule success 48273973806 (2026-12-09T09:45:08Z main), 48263821605, 48254617244, 48247533987; push failure 48265892076 on `fix/ml-retrain-requirements-pin` = known 0-job phantom, ignored (1-line note).

## Evidence
- Latest run 48273973806 job 148198786297 success, log `probe/obi_latest.log` (348 lines): error grep = only false positives (`40470/53250` files updating; stash-drop line in commit step). Fetch step verbatim: `Fetched OBI for 20 symbols` at 09:45:48Z, ~9s after step start. No Traceback/ModuleNotFound/timeout/401/404.
- Latest failing SCHEDULE runs on main: 47500549389 (2026-12-05T08:43:23Z), 47495442925 (2026-12-05T07:43:04Z) - shared Dec-5 auth mode, not timeouts: `##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled` x3, git exit 128 (`probe/obi_fail.log`). No timeout-conclusion schedule run in per_page=20 failure window; corpus timeout:4 is deeper Q2 history.

## Root cause
- Timeout tail (hypothesis, unreproduced): `fetch_and_cache_obi` makes sequential network calls for 20 symbols; if the venue hangs (long per-request timeouts x retries x 20 symbols), total can exceed `timeout-minutes: 10` before any commit - job concludes timed_out, cache write lost. Healthy path is ~9s, so tail is environmental latency, not deterministic.
- failed_step tail sampled = Dec-5 checkout token failures, recovered (current YAML passes `GH_PAT || github.token`; latest checkouts succeed).

## Recovered?
- Yes in sampled window: 4/4 latest schedules green, full 20-symbol fetch. No code change since needed for auth.

## Disposition + draft fix
- SUSPECT/watch. Draft (only if timeouts recur): bound the fetch in-workflow, e.g. `timeout 300 python -c "...fetch_and_cache_obi..." || ::warning:: partial fetch` so a slow venue degrades to partial cache commit instead of a timed_out red run; or raise job timeout 10->15 only with evidence of >10min healthy fetches. Add per-symbol timing print to localize hang if it recurs.
