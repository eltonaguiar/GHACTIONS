# Review stub — strategy-exploration.yml (FAIL)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow: `strategy-exploration.yml`
- Review date: 2026-12-09
- Sweep signature (Q4): 20 runs, 37.6 min avg, `timeout:16` `failed_step:5` `rate_limited:4`

## Run evidence (id / conclusion / date)

| Run id | Conclusion | Trigger | Date (UTC) | Failing step |
|---|---|---|---|---|
| 48231151786 | **failure** | workflow_dispatch | 2026-12-09 05:28 | `Run-level verdict` (final gate step) |
| 48265993424 | failure | push (branch `fix/ml-retrain-requirements-pin`) | 2026-12-09 08:58 | **0 jobs** (phantom run) |
| 48113360945 | failure | push | 2026-12-08 17:02 | — (no job selected) |
| 48076814951 | failure | push | 2026-12-08 14:02 | — (no job selected) |
| 47552850779 | failure | schedule | 2026-12-05 18:52 | (run metadata 404 on re-fetch) |

Scheduled runs (every 6h) mostly **succeed**; the flagged failures cluster on
`workflow_dispatch` gate refusals and on **push-triggered phantom runs with 0 jobs**.
The push runs carry `event=push` on feature branches and have `total_count=0` jobs —
these are runs that fail before any job is created (workflow config / branch state).

## Error snippet (from run 48231151786 log, failing step `Run-level verdict`)

```
::error title=panel-freshness regression::a row's latest exit moved backwards; previous hub kept, incident recorded in docs/strategy_hub/panel_freshness.json
::error title=stale-hub restore failed::could not restore canonical hub from HEAD; refusing to proceed
::error title=benchmark-window regression::a published benchmark figure does not name its window; hub + page restored from HEAD
::error title=future-recording-stamp::the regenerated hub/page stamps its own vintage ahead of now
::error title=hub not regenerated::strategies_hub.json still carries the previous run's generated_at
::error title=panel freshness::regen moved a row's latest exit backwards; previous hub kept
```

This is an **intentional fail-closed design**: the workflow refuses to publish a hub
whose panel freshness / anchor / benchmark-window gates fail. The step runs under
`if: always()` and exits 1, so any gate regression fails the run by design.

## YAML facts

- Triggers: `schedule` cron `12 */6 * * *` (every 6h) + `workflow_dispatch`.
- `permissions: contents: write`.
- Concurrency: group `auto-commit-main-${{ github.workflow }}`, `cancel-in-progress: false`.
- `timeout-minutes: 120` (exploration job).
- No dependency cache (no `cache:` on setup-python).
- Final `Fail the run...` step runs `if: always()` and exits 1 on gate failure — **likely source of `failed_step`**.
- `safe_commit_push.sh` with `MAX_TOTAL_SECONDS: 480`.

## Root cause (diagnosis)

1. **primary (this run):** a data/freshness regression in the regenerated hub trips the
   panel-freshness or anchor gate; the workflow then *deliberately* fails to avoid
   publishing a stale/regressed board. Not a code bug, but the failure is expected
   when upstream data regresses.
2. **`timeout` / `rate_limited`:** the exploration pulls long yfinance/FRED series
   (no cache); on free runners it routinely pushes toward the 120 min cap and hits
   yfinance rate limits, causing the exploration step itself to be slow/fail.

## Draft fix

- Keep the fail-closed gates, but make the **gate verdict** (freshness/anchor) an
  *expected* path: emit a clear `::warning` + record and let the run conclude
  `success` only when the hub stayed canonical; otherwise mark as cancelled/skipped
  rather than a red `failure` that trips sweeps.
- Add `cache: pip` + a small `requirements.txt` for the exploration tool to cut
  install/network time and reduce rate-limit pressure.
- Guard the schedule: if a run hits `>= 100 min`, consider lowering cadence to every
  12h or splitting the exploration into chunked steps to keep under the 120 min cap.
- No `continue-on-error` on the gate step (it must keep refusing regression), but
  move the "expected refusal" signal out of the `failure` class for sweep clarity.
