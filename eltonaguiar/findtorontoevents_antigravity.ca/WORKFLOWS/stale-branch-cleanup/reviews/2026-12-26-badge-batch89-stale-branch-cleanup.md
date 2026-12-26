# Review: stale-branch-cleanup

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 50745674471 (success, schedule, main, 2026-12-21 01:46 EST (weekly, last tick))
**Verdict: GREEN_VERIFIED (with caveats)** · batch 89 (T394)

## Evidence

> 2026-12-21T06:47:32.4362710Z ##[notice]stale-branch-cleanup mode=dry-run candidates=0 deleted=0
> 2026-12-21T06:47:01.3434432Z GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/compare/main...backup%2Frepo-clean-unbacked-2026-11-24 - 404 with id 6C51:62EB3:396CF3C:A5527C7:6B28CB64 in 910ms
> 2026-12-21T06:47:28.2366043Z GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/compare/main...gh-pages - 404 with id 6C51:62EB3:3972ECD:A563C31:6B28CB7F in 862ms

## What it did

Enumerated branches and reported `mode=dry-run candidates=0 deleted=0` - nothing was old enough and merged to delete, and the scheduled run cannot delete anyway (see caveats). Two `compare/main...<branch>` calls returned 404 while the branch list had returned those names.

## Caveats

- Scheduled runs are always dry-run: `dry_run` is a workflow_dispatch input defaulting to `true`, and `context.payload.inputs` is undefined on a schedule, so `dryRunInput` falls back to `'true'`. Deletion only happens on a manual dispatch with `dry_run=false`.
- Two branches listed by `listBranches` 404 on `compare`: `backup/repo-clean-unbacked-2026-11-24` and `gh-pages`. Either they vanished between the two calls or the compare API disagrees with the branch list - worth a look before trusting a `candidates=0` result.
- This is the weekly tick from 2026-12-21, five days old; the next scheduled run is 2026-12-28 06:31Z.

## Next run must show

Same dry-run notice on 2026-12-28, and the two compare 404s explained (branch gone vs API mismatch); a `candidates>0` line would be the first time the report has anything to say.
