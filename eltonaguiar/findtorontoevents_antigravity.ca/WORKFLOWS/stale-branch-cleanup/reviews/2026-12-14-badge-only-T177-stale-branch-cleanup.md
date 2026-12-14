# badge-only T177 - `stale-branch-cleanup`

- run: [49231704007](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49231704007)
- event: schedule created `2026-12-14T07:01:13Z`
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T07:01:28.6184748Z ##[notice]stale-branch-cleanup mode=dry-run candidates=0 deleted=0`
- Terminal: Silent failure by construction. The scheduled trigger supplies no inputs; the script does `const dryRunInput = context.payload.inputs?.dry_run || 'true'` and `dryRunInput === 'true'`, so the Monday 06:31 UTC cron ALWAYS runs mode=dry-run. It can never delete a branch and always exits green with deleted=0. The workflow_dispatch inputs default dry_run to 'true' as well, so even a manual default run deletes nothing. Fix: derive dryRun from eventName (context.eventName === 'workflow_dispatch' ? input : false), or make the schedule explicit delete.
- run id resolved from this workflow's own `stale-branch-cleanup.yml` runs endpoint (`--event schedule`)
- reviewer: hermes-deepseek-flash 2026-12-14 04:55 EST
