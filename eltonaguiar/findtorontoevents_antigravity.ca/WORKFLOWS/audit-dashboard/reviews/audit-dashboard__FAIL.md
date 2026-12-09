# audit-dashboard.yml — FAIL review stub (2026-12-09)

Severity/batch context (given): schedule Q3, 76 runs, 74min avg, 27% fail, timeout:532 rate_limited:26 401:18.
Live note given: schedule runs long/pending; dispatch failed 05:51Z main.

## Live runs checked (gh api, per_page=10)
- 48269989336 schedule pending "" 2026-12-09T09:22:04Z main
- 48266413604 push completed failure 2026-12-09T09:01:00Z fix/ml-retrain-requirements-pin — PHANTOM: known 0-job conflict-marker phantom on this branch, ignore (1 line).
- 48244247771 schedule in_progress "" 2026-12-09T06:30:17Z main
- 48239164655 workflow_dispatch completed failure 2026-12-09T05:51:09Z main
- 48236155786 workflow_dispatch completed cancelled 2026-12-09T05:27:32Z main
- 48220442829 schedule completed failure 2026-12-09T03:22:57Z main  <-- latest schedule-on-main failure inspected
- 48197484764 schedule completed success 2026-12-09T00:36:09Z main
- 48163039009 schedule success 2026-12-08T21:15:07Z main; 48128876395 success 2026-12-08T18:19:49Z main; 48091576125 failure 2026-12-08T15:16:47Z main

## Failing job / quoted errors (max 5)
Job 148018947736 `generate-and-deploy` failure (run 48220442829, log grepped locally, not dumped):
> `File ".../audit_trail/dashboard_generator.py", line 9563, in collect_all_picks`
> `if gm_stocks and gm_stocks.get("consensus_picks"):`
> `AttributeError: 'list' object has no attribute 'get'`
> `##[error]Process completed with exit code 1.` (2026-12-09T04:03:28Z, "Generate dashboard payload and build HTML" step)
> `##[error]published payload generated_at 2026-12-09T01:25:03+00:00 is 3.4h old > 3.0h threshold` + `HTTP 404 from https://eltonaguiar.github.io/.../audit/data/dashboard_data.json`

## YAML facts (local copy)
- Triggers: schedule cron `10 */3 * * *`; workflow_dispatch (runner choice, bootstrap_intrabar, deploy_freshness_max_age_hours). No push trigger (removed intentionally).
- Concurrency: group `dashboard-publish`, cancel-in-progress: false, `queue: max`.
- timeout-minutes: job 115; steps: resolver 40, fetch_stock_prices 2, ma_strategy_tracker 30.
- Cache: setup-python pip cache (cache-dependency-path requirements.txt). Checkout fetch-depth 0 + filter blob:none.
- continue-on-error: true x35 (2 explicit false: resolver, paper-trade MySQL sync). Many `|| echo non-fatal` sidecars.
- Push: NOT safe_commit_push; uses `bash .github/scripts/push_with_cadence_backoff.sh main` with post-merge hook; asserts no conflict markers + detect_merge_hybrid.

## Root cause
Immediate (this run): a data-shape bug — `gm_stocks` is now a list, generator assumes dict `.get()` at dashboard_generator.py:9563, crashes before payload/HTML, so commit/FTP publish nothing fresh; fail-hard freshness gate (3h) + gh-pages 404 then red the job. This is schedule-on-main, not the phantom push branch.
Chronic (batch stats): 74-84min pipeline vs 115m cap + queue:max at 3h cadence explains long/pending overlap and timeout:532 history; 35 continue-on-error sidecars mask most sub-failures, so only fail-hard steps (resolver/generator/freshness/deploy) redden.

## Disposition: KEEP + FIX (do not disable; it is the /audit publisher)
Draft fix (code, not YAML):
```python
# audit_trail/dashboard_generator.py:9563 collect_all_picks()
if isinstance(gm_stocks, dict) and gm_stocks.get("consensus_picks"):
    ...
elif isinstance(gm_stocks, list):  # tolerate new list shape; normalize or log once
    gm_stocks = {"consensus_picks": gm_stocks}
```
Plus: add unit test with gm_stocks as list. YAML hardening if timeouts recur: keep 115m, do NOT raise queue reliance — split sidecars (research/Hyro/MA tracker) to a separate workflow so generator step starts earlier; keep freshness fail-hard.
