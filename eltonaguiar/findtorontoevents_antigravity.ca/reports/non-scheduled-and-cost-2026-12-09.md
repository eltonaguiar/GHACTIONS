# Non-scheduled review, financial value, and frequency — 2026-12-09

Derived from `INDEX.json` (442 workflows, usage export for the 2026-12 window) plus the stored
workflow YAMLs. Costs are minutes, not dollars. `wasted` = failing-run minutes.

## 1. Non-scheduled, active: 69 workflows

| event | count |
|---|---|
| workflow_dispatch | 31 |
| pull_request | 22 |
| push | 9 |
| workflow_run | 4 |
| workflow_call | 3 |

- **37 of 69 ran <=3 times in the window** — one-off or cold, not regularly scheduled work.
- **None has zero completed runs**, so none is a dead shell.
- They account for **26,352 of 156,398 minutes (16.8%)**.

**Is there harm in keeping them enabled?** For the 31 dispatch-only ones, no compute cost while
idle, so the harm is inventory noise and accidental triggers, not spend. The expensive
non-scheduled workflows are the **push/PR gates**, which fire on every event:
`ci-tests` 849 runs / 14,106 min, `workflow-lint` 808 / 818, `protected-path-guard` 779 / 1,102,
`no-stale-db-passwords` 1,072 / 1,090, `deploy-competition-to-site` 1,013 / 1,454.

**Did they run recently only because we ran them for a fix?** Partly. Every dispatch workflow in
the top list last ran inside a few minutes of 2026-12-08T21:50Z, which is the fingerprint of a
batch manual re-run during today's fix cycle, not of organic use. Anything whose only recent run
sits in that cluster and has <=3 runs total should be treated as *cold*, not *active*.

## 2. Financial / strategy workflows: 155 workflows

- **57** write into the audit/picks paths — `audit_dashboard/`, `audit_trail/`,
  `dashboard_data.json`, `active_picks*`, `picks_now*`. Those are the ones whose output can reach
  **findtorontoevents.ca/audit**; the rest stop at paper/research artifacts.
- They consume **63,936 minutes = 40.9% of the whole estate**.

**Do they provide value?** By the repo's own audit, not as proven edge: 0/23 hypotheses survived
the clean out-of-sample/effective-N/capital gates, all 9 asset classes report
`sizing_allowed: false`, and the dashboard's own README warns the short-recency slices look
strong while the long tail is negative (CRYPTO last-10 ~60% WR vs all ~1,650 rows ~38%).
So the honest reading: these workflows **supply the audit page** (a monitoring surface) but
**do not produce tradeable proven edge**. Keep the ones feeding /audit; treat the rest as
research whose cost should be justified per workflow.

Cost outliers worth a decision:
| min | runs | avg/run | fail% | workflow |
|---|---|---|---|---|
| 11,338 | 33 | **343.6** | 0.0 | discord-bot.yml |
| 6,750 | 252 | 26.8 | 2.13 | copy-trader-intelligence.yml |
| 6,103 | 206 | 29.6 | 0.0 | alpha-engine-fast.yml |
| 5,649 | 76 | 74.3 | **27.27** | audit-dashboard.yml |
| 5,620 | 106 | 53.0 | 0.0 | alpha-engine-live.yml |
| 5,291 | 374 | 14.1 | 0.0 | gainer-predictor.yml |

`discord-bot` at **343.6 min/run** is 7.2% of the entire estate in 33 runs — that is a hang or a
timeout, not work.

## 3. Most frequent — can frequency be cut?

| runs | avg | wasted min | triggers | workflow |
|---|---|---|---|---|
| 1,174 | 1.0 | 0 | schedule,dispatch | meme-scanner-v2 |
| 1,072 | 1.0 | 0 | pull_request,push | no-stale-db-passwords |
| 1,013 | 1.4 | 0 | push,dispatch | deploy-competition-to-site |
| 895 | 2.3 | 11 | push,dispatch | ci.yml |
| **849** | **16.6** | **8,567** | pull_request,push | **ci-tests** |
| 808 | 1.0 | 126 | pull_request,push | workflow-lint |
| 779 | 1.4 | 48 | pull_request,push | protected-path-guard |

**Frequency is not the lever; duration and failure are.**
- `meme-scanner-v2` runs 1,174 times at 1.0 min — cheap per run, and cutting cadence would cost
  coverage for almost no saving.
- **`ci-tests` alone is 8,567 of the 11,686 wasted minutes (73%)** at 16.6 min/run and 60.73%
  failure. Cutting its cadence is the wrong fix: the failures are a gate defect (the
  `always()` vs recording-stamp conflict), and every red run is 16.6 minutes spent producing a
  verdict nobody can act on.
- The one true cadence target is a **long-run** workflow: `discord-bot` 343.6 min/run.

## Worklist produced
1. Resolve the `ci-tests` failure (biggest single recovery: up to 8,567 wasted min/cycle window).
2. Investigate `discord-bot` 343.6 min/run — likely hang; a timeout would reclaim ~11k min.
3. `audit-dashboard`: 74.3 min avg at 27.27% failure with `timeout-minutes: 115` below its own
   measured 125 (already carded as t_a76a7a64).
4. Cold non-scheduled workflows that last ran in the 21:50Z batch: reclassify as cold, do not
   count as active coverage.
