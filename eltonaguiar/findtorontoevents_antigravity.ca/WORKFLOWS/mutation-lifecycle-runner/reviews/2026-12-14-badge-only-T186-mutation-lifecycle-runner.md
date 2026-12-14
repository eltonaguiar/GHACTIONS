# badge-only T186 - `mutation-lifecycle-runner`

- run: [49219152791](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49219152791)
- event: schedule created `2026-12-14T05:24:26Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T05:24:59.6751724Z counts: promote=0 kill=0 stale_expire=3389 flag_artifact=0 hold=796 already_terminal=0`
- supporting: `2026-12-14T05:24:59.6751167Z applied:      False`
- supporting: `2026-12-14T05:24:59.6752505Z Stale-expire (age >= 30d, no own picks): 3389 mutations`
- note: Daily cron '13 5 * * *' runs the dry-run step by design (workflow lines 53-57). The apply arm (line 59-64) requires workflow_dispatch inputs.apply=true AND repo variable MUTATION_LIFECYCLE_ENABLED=1; the variable is absent from the repo variables list (9 vars returned, none named MUTATION_LIFECYCLE_ENABLED), so promote=0 / kill=0 and 3,389 stale-expire mutations sit unapplied. Documented staged rollout (workflow header), owner-gated — warning only.
- run id resolved from this workflow's own `mutation-lifecycle-runner.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:15 EST
