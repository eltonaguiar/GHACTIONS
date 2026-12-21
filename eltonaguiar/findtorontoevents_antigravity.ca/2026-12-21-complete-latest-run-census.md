# 2026-12-21 COMPLETE latest-run census (corpus-independent)

Method: read all `435` files in `.github/workflows` via `GET /actions/workflows/<file>` and take
the newest run from the embedded payload. No REST token, no corpus. Supersedes the
window-limited failure set in `2026-12-21-latest-runs-coverage-and-corrections.md`.

| metric | value |
|---|---|
| workflows read | 435 |
| last run today | 338 |
| last run before today | 92 |
| no run at all | 5 |
| **latest run today FAILED** | **18** |

`18` counts workflows whose *latest* run today failed. It is not a count of failed runs: a
workflow that ran 20 times with 19 successes and a failing newest still appears once.

## The 18

| time (UTC) | workflow |
|---|---|
| 03:42:00 | `schema-drift-audit.yml` |
| 04:31:45 | `mysql-stale-picks-resolver.yml` |
| 04:37:34 | `db-backup-email.yml` |
| 05:04:15 | `scrape-events.yml` |
| 05:48:01 | `genome-price-integrity-guard.yml` |
| 06:52:09 | `quant-auditor-deep-nightly.yml` |
| 07:05:52 | `db-sync-to-mirror.yml` |
| 08:20:28 | `auto-shutdown-monitor.yml` |
| 09:10:10 | `fetch-movies-v3.yml` |
| 14:13:40 | `forex-smart-picks.yml` |
| 14:51:52 | `weekly_score_quartile_spread.yml` |
| 18:09:08 | `clean-ledger-v2-rebuild.yml` |
| 18:34:59 | `buy-now-analysis.yml` |
| 18:36:27 | `goldmine-tracker.yml` |
| 19:47:09 | `traditional-test-portfolios.yml` |
| 22:56:30 | `deploy-competition-to-site.yml` |
| 23:05:24 | `torontoevent-spike-scanner.yml` |
| 23:11:07 | `sports-clv-closing-capture.yml` |

## Withdrawn figures

Earlier notes claimed 166, then 129, then 71 workflows were "stale". All three are withdrawn.
They were computed from `INDEX.json.last_completed_run`, whose values are far older than the
snapshot date, so the computed age measured corpus staleness. 28 of 30 spot-checks had
actually run within a day. There is no broken-by-silence population.

## Still valid

- `gha-queue-audit.yml` is not the canceller (its own report: 20 cancels at 244-2645 min).
- The 293 cancellations in the 18:09-23:06Z window are newer-pending eviction (`jobs=0` plus a
  newer same-workflow run), and most affected workflows are `ubuntu-latest`, not gx10.
- PR #2535 (spike-scanner challenge retry) is open and mergeable.
- Five workflows last ran 2026-12-09 in one 4-minute batch and all failed, but they are
  monthly/quarterly crons, so that is expected idling, not a defect.