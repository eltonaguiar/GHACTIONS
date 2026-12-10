# All three ML monitors are fixed on main — and the "before" is cited one cycle earlier

**Measured 2026-12-10T20:53:22Z**.

## Merged

| PR | defect | state |
|---|---|---|
| #2091 | `ml_health_monitor` read `features_online`/`active_features`; the report writes `alive_features` — `features_online` was 0 by construction | **merged** |
| #2092 | `feature_health._extract_ml_features` assigned `btc_trend` only in the `BUY`/`LONG` branch and used it in `SELL`/`SHORT`, so every short pick aborted the report | **merged** (`8c26e4a7`), 13 checks green, `main` carries the hoist at **51,298 B** |
| #2094 | `assert_model_freshness` aged artifacts by checkout mtime, so every artifact was 0.00d old | **merged** |

## The "before", cited

`alpha-engine-live` run `48617908529` (schedule, created 18:35:05Z), log line at **19:05:55Z**:

```
[FEATURE HEALTH] Report failed (non-fatal): cannot access local variable 'btc_trend'
where it is not associated with a value
```

That is one cycle before the merge and is the last known instance of the defect.

## The prediction, stated before the evidence

- run `48640434360` (created **20:28:57Z**, sha `b5fc9328`) **predates the merge** — I checked the file at that sha and the hoist is absent, so it must print `Report failed` one more time.
- The **22:25Z run** is the first queued after `8c26e4a7`. It must print either

  ```
  [FEATURE HEALTH] Score=… (n/32 alive)
  ```

  or another line, and `feature_health_report.json` must gain a **new `generated_at`** and a pick sample larger than 5.

If the 22:25Z run prints `Report failed` again, then something other than this call site is firing, and the correct move is to read its sha before re-diagnosing — the same rule that has reversed my conclusion three times in this arc.

## Also fixed this cycle

`live-monitor-refresh` was RED with no recorded output chain. The auto-deriver keys on `git add` paths and found none because the workflow writes **entirely through the site's PHP admin API** — `live_signals` (scan/expire), `live_trade` (track/auto_execute/recalculate_kelly), `breaker_live` (check), `hour_learning` (analyze/apply), keyed with `SM_ADMIN_KEY` from secrets. Recorded as `state: partial-api`, `on_main: true`, `non_writer_readers: 8` — eight **code** files referencing those endpoints (the 14 total includes `gha_logs/*.jsonl`, `docs/` and `reports/` prose, counted separately).

That is also the direct answer to *"where does the financial output go?"* for this workflow: to the live-monitor site DB over HTTP — not a repo artefact, and not `/audit`.

## Rule

**Record the chain in the medium it is written in.** An output chain that only understands `git add` cannot describe a workflow whose output is an HTTP call — and reporting "no chain" for one is a bug in the checker, not a defect in the workflow.
