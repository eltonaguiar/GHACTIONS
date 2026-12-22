# Workflow review: my third of the active set (omp)

First 132 of 397 active workflows (API listing order), reviewed 2026-12-21T23:4xZ.
Verdicts from each workflow's latest main-branch run (REST API; neo when the API was rate-limited).

| verdict | count |
|---|---|
| GREEN | 107 |
| NO-VERDICT | 14 |
| RED | 6 |
| SKIPPED | 2 |
| NEVER-RAN | 1 |
| CANCELLED | 1 |
| NO MAIN RUN | 1 |

## Not green

| verdict | workflow | total runs | latest | at |
|---|---|---|---|---|
| NEVER-RAN | `_schedule-fields.yml` | 0 |  | - |
| NO-VERDICT | `ai-tournament-price-tracker.yml` | 219 | IN_PROGRESS | 2026-12-21T23:43:06Z |
| NO-VERDICT | `alpha-engine-daily-picks.yml` | 192 | QUEUED | 2026-12-21T22:18:13Z |
| NO-VERDICT | `alpha-engine-fast.yml` | 6621 | PENDING | 2026-12-21T22:12:35Z |
| NO-VERDICT | `alpha-engine-live.yml` | 2315 | IN_PROGRESS | 2026-12-21T22:26:05Z |
| RED | `auto-shutdown-monitor.yml` | 207 | FAILURE | 2026-12-21T08:20:28Z |
| CANCELLED | `automated-reporting.yml` | 254 | CANCELLED | 2026-12-21T09:41:32Z |
| NO-VERDICT | `backtest-and-deploy.yml` | 1302 | QUEUED | 2026-12-21T20:57:17Z |
| RED | `branch-large-file-dup-guard.yml` | 1020 | FAILURE | 2026-12-20T06:29:59Z |
| RED | `buy-now-analysis.yml` | 855 | FAILURE | 2026-12-21T18:34:59Z |
| NO-VERDICT | `claude-gainer-tracker.yml` | 1498 | QUEUED | 2026-12-21T20:11:33Z |
| NO-VERDICT | `claudes-test-portfolios.yml` | 7950 | PENDING | 2026-12-21T22:50:15Z |
| RED | `clean-ledger-v2-rebuild.yml` | 97 | FAILURE | 2026-12-21T18:09:08Z |
| NO-VERDICT | `copy-trader-intelligence.yml` | 7090 | PENDING | 2026-12-21T22:56:51Z |
| NO-VERDICT | `cross-aggregator.yml` | 8097 | PENDING | 2026-12-21T23:04:13Z |
| NO-VERDICT | `daily-feed-summary.yml` | 2529 | PENDING | 2026-12-21T22:10:22Z |
| NO-VERDICT | `dashboard-pick-trader.yml` | 4740 | PENDING | 2026-12-21T22:41:07Z |
| RED | `db-backup-email.yml` | 209 | FAILURE | 2026-12-21T04:37:34Z |
| NO MAIN RUN | `db-password-leak-guard.yml` | 2290 |  | - |
| RED | `db-sync-to-mirror.yml` | 237 | FAILURE | 2026-12-21T07:05:52Z |
| NO-VERDICT | `deploy-battleground-ftp.yml` | 5535 | PENDING | 2026-12-21T23:06:41Z |
| NO-VERDICT | `deploy-competition-to-site.yml` | 29362 | QUEUED | 2026-12-21T22:56:30Z |
| SKIPPED | `deploy-findcryptopairs-ftp.yml` | 8968 | SKIPPED | 2026-12-21T22:36:18Z |
| SKIPPED | `deploy-fte-index.yml` | 321 | SKIPPED | 2026-12-21T10:31:19Z |
| NO-VERDICT | `dna_strategy_pipeline.yml` | 1269 | PENDING | 2026-12-21T20:47:06Z |

## Notes
- `_schedule-fields.yml` is the only active workflow that never ran (0 runs ever).
- `db-password-leak-guard.yml` has 2,290 runs but no main-branch run; its latest run is on another branch.
- 14 workflows had a pending/queued/in-progress latest run: no verdict yet, not a failure.
- `buy-now-analysis` and `clean-ledger-v2-rebuild` are the two REDs already explained (runner workspace), the other four REDs are older failures (auto-shutdown-monitor, branch-large-file-dup-guard, db-backup-email, db-sync-to-mirror).
- Sheet coverage: 4 workflows of my third are missing from the Google sheet: audit4-page.yml, deploy-penny-backend.yml, deploy-php-snapshot.yml, disabled, fix-survival.yml, literal-secret-ratchet.yml, measure-test-costs.yml, ops-db-egress-probe-hosted.yml, ops-db-egress-probe.yml, ops-won-rows-probe.yml.
- The `Assignee` column is stale (e.g. hermes-deepseek-flash-psc holds 291 rows); treat it as a hint, not ownership.
- Remaining two thirds of the active set are unassigned: they need other workers.
## The four older REDs, diagnosed (same day, from their latest failed run logs)

| workflow | run | decisive log line | class |
|---|---|---|---|
| auto-shutdown-monitor.yml | 50759094361 | `##[error]HARD_STOP sources detected - review the monitor output above` | BY-DESIGN alarm: it fails when a HARD_STOP source is seen. Needs a human to review the sources, not a code fix. |
| branch-large-file-dup-guard.yml | 50591389955 | `TypeError: findings.map is not a function` in detect-duplicate-large-blobs | CODE: the script expects findings to be an array and it is not (probably an error object returned instead). |
| db-backup-email.yml | 50729403786 | `RuntimeError: No databases exported successfully` | DATA/CREDS: every DB export failed; needs the export tooling or credentials checked. |
| db-sync-to-mirror.yml | 50748305919 | `error: Path 'genome/results/...' not uptodate; will not remove from working tree` | RUNNER WORKSPACE (same class as Clean Ledger / Buy Now): leftover files in the gx10 checkout block the reset. |

The last one is the third workflow hit by the stale/dirty runner workspace, which strengthens the case for cleaning or ephemeral runners.
## Denominator correction (peer 43384, 2026-12-22)

4 of the 397 active entries are GitHub system workflows (`copilot`, `dependabot-updates`, `update-graph`, `pages-build-deployment`): they have no file under `.github/workflows` and their per-workflow run lookup 404s, so they can never have a verdict. The reviewable population is 393. Counting "397 covered" counts 4 that cannot be covered.

Across all three slices (peer's record): 338 GREEN, 20 RED of which 6 are guards or floors firing correctly, so about 14 genuine defects, mostly the incomplete-checkout class. `torontoevent-rapid-validation` (50920283309, gx10 runner-b) was the last undiagnosed RED: `rapid_validation/api/` was absent so the db_config.php write failed ("No such file or directory"), and the step also warns the TORONTOEVENT_DB_USER/PASS secrets are empty.
