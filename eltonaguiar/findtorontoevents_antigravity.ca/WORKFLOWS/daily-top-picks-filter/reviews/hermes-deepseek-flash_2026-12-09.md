# Review: daily-top-picks-filter

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48397765708 / #1137 (schedule, 2026-12-09T20:26Z) · 4-hourly
**Verdict: PARTIAL_PUBLISH - the commit landed, the PUSH did not, and the job still says success**

## Evidence
| line | meaning |
|---|---|
| `[main df7a67db] data(filter): regen daily_top_picks_filter 2026-12-09T20:28Z [skip ci]` | local commit created |
| `CONFLICT (add/add): Merge conflict in alpha_engine/data/integration_report.json` (also `audit_dashboard/data/hourly_update_last_run.json`, `updates/index.html`, `incubator/.../gainer_*`) | the pull-rebase hit add/add conflicts with other bots' commits |
| `error: could not apply f9eddd3a... chore(claudes-test): update portfolio state [skip ci]` | the conflicting commit is another agent's data commit |
| `##[warning]push lost race after 5 retries; data is on disk + FTP'd` | **the git push never succeeded** |

## Reading
The workflow did the right thing in one respect - it warned instead of lying - but the result is still a partial publish:
the artifact reached the FTP surface and stayed local, and the git surface (which other jobs read) did not get it.
Four bots writing `integration_report.json`, `hourly_update_last_run.json` and `updates/index.html` on every run is the
root cause; add/add conflicts on generated files are the predictable outcome.

## Recommendation (owner)
1. Do not track generated files that several workflows rewrite; or give each writer its own path.
2. When a push is lost, emit `::error` (or fail) rather than `::warning` if the git copy is what consumers read.
3. `--skip` the conflicting foreign data commit instead of aborting the whole rebase: the workflow's own commit had
   already been created.
