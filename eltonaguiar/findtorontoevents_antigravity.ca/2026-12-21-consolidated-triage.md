# 2026-12-21 complete GHA triage - consolidated

Consolidates the 2026-12-21 work: one authoritative failure set, the eight triaged step+exit
results, and the three analyses I retracted along the way, so a later reader does not act on a
withdrawn figure.

## Census (corpus-independent)

Method: `GET /actions/workflows/<file>` for all 435 files, newest run from the embedded payload.
No REST token, no corpus, not window-limited.

| metric | value |
|---|---|
| workflow files read | 435 |
| last run on 2026-12-21 | 338 |
| last run before that | 92 |
| never run | 5 |
| **latest run on 2026-12-21 FAILED** | **18** |

`18` counts workflows whose newest run that day failed. It is not a count of failed runs.

## The 18, with the 8 newly triaged

| time | workflow | step | exit |
|---|---|---|---|
| 03:42Z | `schema-drift-audit.yml` | Run schema drift check | 1 |
| 04:31Z | `mysql-stale-picks-resolver.yml` | track | ? |
| 04:37Z | `db-backup-email.yml` | (not read) | ? |
| 05:04Z | `scrape-events.yml` | (not read) | ? |
| 05:48Z | `genome-price-integrity-guard.yml` | Price-integrity sweep over genome/data | 2 |
| 06:52Z | `quant-auditor-deep-nightly.yml` | (not read) | ? |
| 07:05Z | `db-sync-to-mirror.yml` | (not exposed) | 1 |
| 08:20Z | `auto-shutdown-monitor.yml` | (not exposed) | ? |
| 09:10Z | `fetch-movies-v3.yml` | Run actions | 2 |
| 14:13Z | `forex-smart-picks.yml` | Run Forex Smart Picks Scanner | 2 |
| 14:51Z | `weekly_score_quartile_spread.yml` | Check spread vs floor | 1 |
| 18:09Z | `clean-ledger-v2-rebuild.yml` | Rebuild at_pick_outcomes_v2 | 1 |
| 18:34Z | `buy-now-analysis.yml` | analyze-and-track | 1 |
| 18:36Z | `goldmine-tracker.yml` | track-and-maintain | 1 |
| 19:47Z | `traditional-test-portfolios.yml` | Run Traditional Test Portfolios | 1 |
| 22:56Z | `deploy-competition-to-site.yml` | Bootstrap claudes_test state files | 2 |
| 23:05Z | `torontoevent-spike-scanner.yml` | transient GoDaddy challenge | - |
| 23:11Z | `sports-clv-closing-capture.yml` | 0 events_in_window | - |

## The one that matters most

`schema-drift-audit.yml` is a **guard**, and exit 1 is its documented success-in-the-negative:
`tools/db_schema_snapshot.py` line 6 states `--check  # exit 1 if drift detected`, and line 262
returns 1 when `diff_schemas()` produces any table/column added, removed or retyped item.
So the job did not break; the schema of `ejaguiar1_stocks` moved.

Next step is `--diff` (prints the list, exits 0) to learn *which* items, then either regenerate
the baseline (intentional drift) or fix the migration (accidental). Never add `|| true`.

## Withdrawn - do not use these

| claim | why withdrawn |
|---|---|
| "166 stale workflows" | computed from `INDEX.json.last_completed_run`; 28 of 30 spot-checks had run within a day |
| "129 / 71 stale" | same defect, different filter |
| "the queue reaper cancels them" | its own report: 20 cancels aged 244-2645 min, zero overlap with my 130 |
| "34 failures across 17 workflows" | true but window-limited to 18:09-23:06Z; missed all early-morning daily jobs |

## Still valid

- 293 of 975 runs in 18:09-23:06Z were cancelled; every sampled one has `jobs=0` plus a newer
  same-workflow run = newer-pending eviction. Mostly `ubuntu-latest`, not gx10.
- PR #2535 retries only the transient challenge with a 900 s budget.
- All 18 failures predate the 2026-12-21T20:11Z offload, so none is runner-caused.

## Limits

Branch `main` only. One newest run per workflow. Ten of the 18 have a step or exit not yet read;
the table says which rather than guessing.