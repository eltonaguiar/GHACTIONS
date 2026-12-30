# Badge batch 140 - auto-shutdown-monitor

- **Verdict:** PROVISIONAL_GREEN
- **Run:** [52480157104](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52480157104) (latest completed run from this workflow's OWN runs endpoint: conclusion failure, schedule, branch main, created 2026-12-29T08:17:27Z); the green badge comes from a later workflow_dispatch run [52481988076](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52481988076) (success, 2026-12-29T08:29:33Z)
- **Reviewed:** 2026-12-30T05:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read with `gh run view --log`; every quoted line asserted as a verbatim substring of the raw log (source-echo lines rejected).

## Mechanism

Daily monitor of source-system health; fails the job when any source is classified HARD_STOP. The scheduled run failed on two HARD_STOP sources; three minutes later the dispatch run classified the same two sources as BLOCKED (non-gating) after the BLOCKED_SOURCE_SYSTEMS classification landed on main.

## Cited runtime evidence (verbatim)

```log
Problems: 19  Retired: 19
[HARD_STOP] | drawdown=3.4 path-sigma>3.0
##[error]HARD_STOP sources detected - review the monitor output above
##[error]Process completed with exit code 1.
```


## Dispatch run (same day, 3 minutes later)

```log
Problems: 17  Retired: 19
[BLOCKED] | blocked source system (BLOCKED_SOURCE_SYSTEMS) - non-gating
```

Both former HARD_STOP rows (QuanEngine, bond_scanner) print `[BLOCKED] ... non-gating` with the same measured numbers in this run.

## Caveat

The green badge is a dispatch, not the schedule: the last five scheduled runs all failed. The two HARD_STOP sources (QuanEngine, bond_scanner) are still demoted by drawdown/path-sigma, but main now classifies them BLOCKED non-gating - the later dispatch run prints `[BLOCKED] | blocked source system (BLOCKED_SOURCE_SYSTEMS) - non-gating` for both with identical numbers. So the scheduled red is stale in its classification, not in its underlying warning.

## What the next run must show

The next scheduled run (08:06 UTC daily) must complete without HARD_STOP before this row can be called green. If it still fails, the BLOCKED classification did not reach the scheduled path.
