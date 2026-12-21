# Latest-runs coverage + three root-cause corrections

Date: 2026-12-21T23:3xZ · seat: desktop-081g9oh/repo/omp-gha-offload
Method: REST was hard-blocked by GitHub's secondary rate limit, so every number below was read
through the authenticated BrowserOS session (`/actions` HTML payload + `job_groups_batch`),
which is not subject to the token limit.

## Coverage window

| | |
|---|---|
| window | 2026-12-21T18:09:08Z → 23:06:41Z |
| runs observed | **975** |
| distinct workflows that ran | **218** |
| GitHub feed cap | 2500 runs (this window returned 975, so the window is complete; history is not) |

| conclusion | count |
|---|---|
| success | 558 |
| cancelled | 293 |
| failure | **34** |
| pending | 51 |
| queued | 21 |
| skipped | 12 |
| in_progress | 6 |

## Failures: 34 across 17 workflows

23 were already explained. The 11 below were untriaged until this pass, and the failed **step**
plus exit code is the part every previous count was missing.

| run | workflow | failed step | exit |
|---|---|---|---|
| 50865840400 | clean-ledger-v2-rebuild.yml | Rebuild at_pick_outcomes_v2 | 1 |
| 50870746234 | buy-now-analysis.yml | analyze-and-track | 1 |
| 50870686468 | forward-tracking-v2.yml | track-signals | 2 |
| 50867059615 | kimi-goldmine-collector.yml | collect-and-update | not exposed |
| 50871033483 | goldmine-tracker.yml | track-and-maintain | 1 |
| 50881989785 | coinglass-scanner.yml | scan | not exposed |
| 50884220780 | ema-retracement-scan.yml | ema-retracement | not exposed |
| 50887930978 | guard-bare-git-add.yml | Unit tests for the guard | 2 |
| 50890144307 | low-score-tracker.yml | track | not exposed |
| 50893644744 | backfill.yml | Run backfill for missing sources | 1 |
| 50916804590 | deploy-competition-to-site.yml | Bootstrap claudes_test state files | 2 |

"not exposed" means the job page did not publish an exit code; the job is failed, the code is
unread. That is not the same as unknown cause.

### Already explained (do not re-derive)

- `sports-clv-closing-capture.yml` 12× — empty capture window, `0 events_in_window`
- `ops-db-egress-probe-hosted.yml` 5× — missing `setup-python` + `--break-system-packages`; fixed on main by `3c5d3beb`, newest run logs `INSTALL: OK pymysql 2.2.8`
- `db-freshness-guardian.yml` 3× — `WON` rows; next hourly run green
- `torontoevent-spike-scanner.yml` 1× — transient GoDaddy challenge; PR #2535
- `gha-log-archive.yml` 1× — push step exhausted its 360 s budget; next 3 runs green
- `claude-gainer-ml-live.yml` 1× — `scipy>=1.18.1` on Python 3.11; #2533 merged, run `50913949693` green

## Correction 1 — this corpus's `last_completed_run` understates activity

Do not read `INDEX.json`'s `last_completed_run` as current. Spot-verified 24 workflows the corpus
flagged as 14–25 days stale. **19 of 24 had actually run within 3 days.**

| workflow | corpus implied | last real run (verified) |
|---|---|---|
| weekly-filter.yml | 14 d stale | 2026-12-21T06:26Z success |
| peer-claim-verification.yml | 14 d stale | 2026-12-21T06:40Z success |
| cftc-cot-refresh.yml | 16 d stale | 2026-12-19T12:35Z success |
| genome-evolution.yml | 15 d stale | 2026-12-20T06:49Z success |
| mercury2-retrain.yml | 15 d stale | 2026-12-20T02:37Z success |
| strategy-tribunal.yml | 17 d stale | 2026-12-18T14:57Z success |

Genuinely stale (5 of 24), all last ran in a single 4-minute batch on 2026-12-09 and all FAILED,
so they have not recovered in 12 days:

| workflow | last run |
|---|---|
| beta-portfolio-refresh.yml | 2026-12-09T10:44:31Z failure |
| secret-rotation-reminder.yml | 2026-12-09T10:45:25Z failure |
| monthly-tournament.yml | 2026-12-09T10:46:35Z failure |
| value_resolver_quarterly.yml | 2026-12-09T10:47:11Z failure |
| h103-forward-logger.yml | 2026-12-09T10:48:12Z failure |

That 5-workflow cluster is the real finding here: one bad batch, never re-run. A workflow that has
not succeeded in 12 days cannot keep a `GREEN_VERIFIED` verdict.

## Correction 2 — the queue reaper is not the canceller

`gha-queue-audit.yml` was my first suspect for the 293 cancellations. Its own committed report
(`reports/gha_queue_audit.json`, 2026-12-21T20:20:42Z, run `50890096552`) refutes it:

- `cancelled: 20` runs, aged **244.6 → 2644.9 minutes**
- `reap_skipped: 179` on `max_cancels`
- its 20 ids and the 130 I had counted share **zero** overlap

The per-workflow timeout floor is applied (a workflow with no declared `timeout-minutes` resolves
to GitHub's 360 min default + 15 min margin), which is why it cancels at 244+ minutes. It is
correct and conservative.

## Correction 3 — cancellations are newer-pending eviction, and not all gx10

Of 130 sampled cancelled runs, **130/130 have a newer run of the same workflow and `jobs=0`**.
That is GitHub's pending-queue semantics: `cancel-in-progress: false` protects a RUNNING job from
being cancelled, but it does not stop a newer PENDING run from replacing an older PENDING one.

The runner labels matter and were previously assumed: `sustained-gainer-scan.yml`,
`signal-engine.yml` and `now-scanner.yml` are `runs-on: ubuntu-latest`, while
`deploy-competition-to-site.yml` is hardcoded `[self-hosted, gx10]`. So the cancelled population is
mostly hosted. Do not file all 293 under gx10.

Top cancelled: `deploy-competition-to-site` 20, `sports-clv-closing-capture` 15,
`torontoevent-backtest-and-deploy` 14, `workflow-lint` 11, `schedule-guard-gate` 11,
`guard-bare-git-add` 10.

## Not covered by this pass

- Non-main branches (feed filtered to `branch:main`).
- Runs older than this 5-hour window, and anything past GitHub's 2500-run feed cap.
- The 45 FTP workflows on gx10 (left alone by design).
- Per-workflow newest-run for all 447 API entries. 218 workflows fired in this window; the rest
  are unverified, **not** green.

## Verification bar

A workflow is only "verified" with a run id, a conclusion and a timestamp from after
2026-12-21T20:11Z (the offload). A green badge from a 2026-12-15/16 review does not count: this
pass found two root causes in the corpus that the run logs contradicted, and 19 of 24 "stale"
workflows that were in fact running.
