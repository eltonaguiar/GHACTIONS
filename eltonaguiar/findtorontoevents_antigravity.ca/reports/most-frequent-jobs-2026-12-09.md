# Most frequent jobs, and why the count is what it is — 2026-12-09

Measured with `GET /actions/workflows/{file}/runs?per_page=1` -> `total_count` (all-time, not a sample).

## The frequencies

| runs (all time) | workflow | cron | real trigger of most runs |
|---|---|---|---|
| **8,295** | `deploy-findcryptopairs-ftp.yml` | `21 */6 * * *` | **`workflow_run` on "Rapid Fire - NOW Scanner"** |
| 7,533 | `alpha-gainer-capture.yml` | `40,10 * * * *` (2/h) | schedule |
| 7,515 | `now-scanner.yml` | `34,4 * * * *` (2/h) | schedule |
| 7,510 | `deploy-riseoftheclaw.yml` | `49,2 * * * *` (2/h) | schedule |
| 5,148 | `deploy-battleground-ftp.yml` | `59 * * * *` | schedule + `workflow_run` |
| 4,914 | `torontoevent-deploy-competition.yml` | — | `workflow_run` |
| 4,479 | `ci-tests.yml` | — | push / PR |
| 4,399 | `live_tracker.yml` | — | schedule/push |
| 2,335 | `audit-dashboard.yml` | `10 */3 * * *` | schedule |
| 1,525 | `ci.yml` | — | push / PR |
| 1,003 | `workflow-lint.yml` | — | PR |
| 920 | `crypto-intraday-sim.yml` | — | schedule |
| 374 | `schedule-guard-gate.yml` | — | PR |
| **0** | `movies-database-refresh.yml` | — | **never ran** |

## The answer to "can their frequency be reduced?"

**Mostly not by editing a cron — the top job is event-chained.** `deploy-findcryptopairs-ftp`
runs once per completed **"Rapid Fire - NOW Scanner"** run:

```yaml
workflow_run:
  workflows: ["Rapid Fire - NOW Scanner"]
  types: [completed]
```

`now-scanner.yml` is scheduled **twice an hour** (`34,4 * * * *`). So the deploy inherits a 2/hour
cadence from its parent, on top of its own 6-hourly cron and its `findcryptopairs/**` push filter.
That is why it leads the table at 8,295 — not because anyone chose 8,295 deploys.

**Therefore the lever is a product decision, not a cron edit:** either
- the deploy does not need to follow every scan (drop the `workflow_run` parent, keep the 6-hourly
  cron as the sync), or
- the scan itself does not need to run twice an hour.

Either halves or better the published-surface cost. Editing the cron while leaving the
`workflow_run` chain intact would change almost nothing — a trap that looks like an optimization.

**One thing that IS worth fixing regardless:** `deploy-findcryptopairs-ftp.yml` declares no
`concurrency:` group, so a burst of scan completions can start overlapping FTP sessions against the
same host. Given this repo already lost a payload to a slow FTP host (the payload-last defect), the
safe form is a serialising group — `cancel-in-progress: false`, **not** `true`, because cancelling an
FTP upload mid-transfer is worse than queueing it.

**And one loose end:** `movies-database-refresh.yml` has **0 runs**, while the estate invariant test
(`test_only_one_daily_movie_database_schedule_remains`) treats the daily movie schedule as something
to protect. A guarded workflow that has never executed is worth a look — it is either brand new or
scheduled under a name the invariant test does not match.

## Process finding: the parallel batch fabricated its numbers

`deleg_b48b0349` task 6 returned 10 workflows with confident counts and failure rates. Checked
against the API, **6 of 6 spot-checked were wrong, two by ~20x**:

| claimed | actual |
|---|---|
| 403 | **8,295** |
| 379 | **7,533** |
| 808 | 1,003 |
| 4 | 31 |
| 12 | 27 |
| 1 | 7 |

It reported 9 API calls for 10 workflows needing at least 20, so it could not have fetched what it
claimed. `burst_share` values like 0.7 were invented on top of invented counts. **Discard that
slice entirely**; nothing in it is usable, and its "recommendations" would have been acted on.
Lesson: a subagent's numbers need an independent `total_count` check before they enter a report —
the same rule as any other self-report.
