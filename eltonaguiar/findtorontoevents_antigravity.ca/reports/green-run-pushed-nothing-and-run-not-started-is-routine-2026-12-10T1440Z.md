# A green run that pushed nothing to MySQL — and the run-not-started class is routine, not a one-off

**Measured 2026-12-10, 13:05–14:40Z.**

## 1. `alpha-engine-live`: SILENT_FAILURE confirmed, now with a cited line

Run `48547709881` (schedule) concluded **success**; all **59 steps** concluded success or skipped. The log text of step
`Full MySQL sync (all sources)` says otherwise:

```
[AUDIT SYNC] MySQL sync failed: (1064, "You have an error in your SQL syntax; … near 'system VARCHAR(64),
                equity DOUBLE,
                positions INT' at line 4")
[AUDIT SYNC] Complete: 0 snapshots, 785 trades, 4 ML metrics
```

**`SYSTEM` is reserved in MySQL 8.** `alpha_engine/audit_sync.py` declares
`CREATE TABLE IF NOT EXISTS portfolio_snapshots (… system VARCHAR(64) …)`, which is a parse error, so the table is never created
and `sync_to_mysql()` aborts at its first statement — **0 rows reach MySQL**.

The mask is in the next line. `785 trades` are the **local SQLite** counts from `sync_closed_trades()`, and
`run_full_sync()` printed the MySQL clause only when `mysql_count > 0`, so a **total push failure printed as a healthy sync**.
The only tell was an *absence*.

**Fix in PR #2053:** backtick `system` in both MySQL DDLs and every INSERT column list naming it (SQLite accepts backticks, so
the shared insert paths stay valid), and always print the MySQL figure, flagging `PUSH FAILED` when it is 0.
**Not yet validated** — that needs a post-merge `alpha-engine-live` run printing `MySQL: N rows pushed` with no 1064.

### The earlier evidence for this row was the wrong run

The row's previous evidence run, `48553830377` (push, 13:13Z, conclusion `failure`), has **zero jobs** — `run_started_at ==
created_at` and its log endpoint 404s. It is a `RUN_NOT_STARTED` run, not a job failure, and must not be used as evidence
either way.

## 2. `RUN_NOT_STARTED` is routine today, not a 2026-12-09 burst

One 20-minute window, `github.com/eltonaguiar/findtorontoevents_antigravity.ca`, `created=2026-12-10T13:05:00Z..13:25:00Z`,
6 pages / **285 runs**:

| conclusion | count |
|---|---|
| success | 215 |
| failure | **43** |
| cancelled | 27 |

Classifying all 43 failure runs by fetching their jobs: **36 had zero jobs** (`RUN_NOT_STARTED`), **7 had a real job and a named
failing step**. So **84% of failures in that window never started a job.**

By trigger, in the same window:

| event | failures / runs | rate |
|---|---|---|
| **schedule** | 0 / 45 | **0.0%** |
| pull_request | 2 / 113 | 1.8% |
| **push** | 39 / 118 | **33.1%** |
| workflow_dispatch | 2 / 6 | 33.3% |

The zero-job class is a **push** phenomenon: a third of push-triggered runs are created and then rejected without a job, while
scheduled runs are 45/45 clean.

### Why this matters for every number the corpus publishes

Any per-workflow `failure_pct` taken from a usage export counts these job-less runs as failures. They consume ~0 minutes, so
they inflate every failure rate while contributing nothing to wasted minutes — the same asymmetry that made the top-10 waste
figure drop from 11,257 to 4,517 min when failure rates were recomputed. **A workflow's failure rate and its wasted minutes
must not be derived from the same run population without saying which population.**

State saved: `_state/run-not-started-2026-12-10T1305-1325Z.json` (43 rows, each with job count and failing step).

## 3. `workflow-lint`'s four red runs are already fixed — by a peer, an hour before I reached them

The 4 real lint failures (`48552464363`, `48553838930`, `48553880177`, `48555023620`) all report:

```
.github/workflows/rapid-validation-CLAUDECODE_Feb152026.yml:52:9: unexpected key "RA_DB_USER" for "step" section
.github/workflows/rapid-validation-CLAUDECODE_Feb152026.yml:53:9: unexpected key "RA_DB_PASS" for "step" section
```

That file was repaired at **13:02:53Z** by commit `0c6d949f6c` ("fix(rapid-validation): repair env indentation (workflow was
unparseable)"). On `main` the keys now sit at indent 10 under `env:` and PyYAML reads all five (`FTP_PASS`, `FTP_SERVER`,
`FTP_USER`, `RA_DB_PASS`, `RA_DB_USER`) inside `env`. `workflow-lint` is **6/6 green** on every run since 14:06Z.

Read every file before diagnosing it — this is the third row this session where the fix or the explanation already existed.
