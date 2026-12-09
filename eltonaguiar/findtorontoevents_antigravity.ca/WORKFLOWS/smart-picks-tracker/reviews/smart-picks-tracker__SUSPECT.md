# Review stub - smart-picks-tracker.yml

**Status:** SUSPECT (corpus timeout:4, failed_step:1). **Verdict:** Latest schedules green and fast (~80s); timeout tail not reproduced in sampled window - most plausible hang is upstream fapi mirror retries inside the 10-min job cap. Residual masking risk in the engine step (`|| echo ::warning::`).

## Trigger / config (local YAML)
- Cron: `20 * * * *` hourly (same minute as meta-strategy validate - push contention possible), `workflow_dispatch`.
- Concurrency: group `smart-picks-publish`, `cancel-in-progress: false`, no `queue:` (YAML comment documents pending-run single-replace drop, accepted).
- Job `track`: `timeout-minutes: 10`, `contents: write`, python 3.12 (no pip cache; note: no explicit pip install step in YAML - relies on env/requirements?), `continue-on-error` count 0.
- Steps: checkout (`GH_PAT || github.token`) -> setup-python -> `Run smart picks engine + tracker` (env gates PCG5/META_LABEL/COMMODITY_SHORT_ONLY; `python alpha_engine/smart_picks_engine.py || echo "::warning::smart_picks_engine failed"` and same for tracker, plus `generated_at` tripwire notice) -> `safe_commit_push.sh` for `smart_picks.json` + `smart_picks_history.json`.

## Signal (given + live)
- Corpus Q2: schedule 192 runs / 280min, timeout:4, failed_step:1.
- Latest 5: schedule success 48269803452 (2026-12-09T09:20:57Z main), 48260474969, 48251355265, 48244249143; push failure 48265888286 on `fix/ml-retrain-requirements-pin` = known 0-job phantom, ignored (1-line note).

## Evidence
- Latest run 48269803452 job 148184429930 success, log `probe/spt_latest.log` (441 lines): grep errors = only false positives (40468 files, Worker ID) plus YAML comment text; no `##[error]`, no Traceback, no `::warning::...failed`. Engine output shows degraded-but-working upstream:
  - `WARNING | All mirrors failed for /fapi/v1/premiumIndex: Expecting value: line 1 column 1 (char 0)` (also `/fapi/v1/openInterest`, x2 each)
  - `WARNING | CIRCUIT BREAKER: /fapi/v1/premiumIndex failed 3 times - skipping all future calls`
  - `INFO | Saved 2 smart picks to .../alpha_engine/data/smart_picks.json`, `##[notice]smart_picks.json generated_at=2026-12-09T09:21:39.352876+00:00` - fresh, not stale.
- Latest failing SCHEDULE runs on main (failure list, per_page=20): 47499085469 (2026-12-05T08:26:11Z) and 47493889766 - both the shared Dec-5 auth mode, NOT timeouts: `##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled` x3, git exit 128 (`probe/spt_fail.log`, 144 lines, checkout step). No timeout-conclusion schedule run in this window; corpus timeout:4 sits deeper in Q2 history.

## Root cause
- Timeout tail (unreproduced): engine calls Binance fapi mirrors repeatedly; when mirrors hang/slow-fail instead of fast-failing to the circuit breaker, the two sequential python invocations can eat the 10-min job timeout with no output commit. Latest run shows the fast-fail path works (breaker trips, 2 picks saved in ~30s of engine time).
- failed_step/auth tail: Dec-5 checkout-token failures (same fleet-wide pattern as dashboard-pick-trader 47500385097), since recovered (`GH_PAT || github.token` now in YAML; latest checkouts succeed).
- Masking caveat: `|| echo "::warning::... failed"` means a hard engine crash still yields a green job if commit succeeds on stale files - mitigated only by the `generated_at` notice (not a gate).

## Recovered?
- Yes for sampled window: 4/4 latest schedules green, output fresh. Timeout risk is environmental (mirror latency), not a deterministic code failure.

## Disposition + draft fix
- SUSPECT/watch - no urgent fix; do not raise timeout blindly.
- Draft: (a) promote tripwire to gate - fail step if `generated_at` older than run start or `::warning::` emitted (`set -o pipefail`-style capture of both python exit codes, still commit diagnostics); (b) bound mirror retries/timeouts in engine (per-call timeout already trips breaker - ensure total engine budget < job timeout, e.g. `timeout 240 python ...` inside step so job finishes with partial commit instead of `timed_out` conclusion).
