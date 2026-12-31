# Badge batch 146 - backup-verify

- **Verdict:** GREEN_VERIFIED
- **Run:** [49483102061](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49483102061) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion success, created 2026-12-15T06:53:30Z (2026-12-15 01:53:30 EST), head 7059e7e, attempt 1)
- **Reviewed:** 2026-12-31 03:41 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/backup-verify.yml`); whole-run log archive fetched once (`GET /actions/runs/49483102061/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Scheduled backup/restore verification: checks critical data files and proxies, compiles key modules, then files/closes the result issue.

## Cited runtime evidence (verbatim)

```log
[backup-verify] trading_picks proxy: COUNT = 1064
[backup-verify] at_pick_outcomes proxy: COUNT = 52
[backup-verify] All checks PASSED.
Backup Restore Verification: PASSED
```

## Caveat (measured, not assumed)

The workflow's newest completed run is 51676069101 (2026-12-24T22:11:22Z, push on branch fix/worktree-rm-guard, conclusion failure): it has zero jobs and its log is 404, so it is a zero-job branch run, not main state. The last main run, 49483102061, is the one reviewed here.

## What the next run must show

A main-branch run that still prints `[backup-verify] All checks PASSED.` and a nonzero trading_picks proxy count.
