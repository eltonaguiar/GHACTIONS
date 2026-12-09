# gha-job-census.yml — SUSPECT review stub

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Verified: 2026-12-09 (runs per_page=3)

## Runs (latest 3)
- 48265998648 push failure 2026-12-09T08:58:29Z fix/ml-retrain-requirements-pin
- 48243721885 schedule success 2026-12-09T06:26:12Z main
- 48196976871 schedule success 2026-12-09T00:32:46Z main

## Prior failure
- 48160136216 workflow_dispatch failure 2026-12-08 main, step "Commit the census and the ledger"

> cross-repo GET antigravity_review_Nov192026/actions/runs HTTP 404 -> "no repository could be read"

## YAML facts (grep)
- cron: '41 */6 * * *' (line 33, every 6h)
- concurrency.group: gha-job-census (lines 57-58)
- timeout-minutes: 30 (line 64)
- cache: none matched (line 157 is git diff --cached, not a cache)

## Root cause / disposition
No failing scheduled runs; Dec 9 schedules succeed. Dispatch-only failure is a test/cross-repo artifact: referenced repo antigravity_review_Nov192026 returns 404 for actions/runs, test treats unreadable repo as fatal.
Disposition: KEEP. Optionally soften cross-repo 404 in test to warn+skip, but scheduled census is healthy — no urgent change.
