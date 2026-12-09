# Review: daily-picks-snapshot

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Runs:** #180 (dispatch, 15:55Z success), #179/#178/#177 (dispatch, failure), #174 (schedule, 12-08 22:10Z success)
**Verdict: GREEN_VERIFIED on the SCHEDULE; the failures are non-schedule runs and they fail correctly**

## The two run populations must not be mixed
| event class | result in window |
|---|---|
| `schedule` (#169-#174, daily ~22:1xZ) | success |
| `workflow_dispatch` (#177, #178, #179 at 14:21/15:15/15:25Z) | failure |
| `push` (#175, #176 at 09:01/10:47Z) | failure |

## Why the failures are not a defect
The failure log shows the endpoint returning an empty snapshot and the workflow refusing it:

    print('::error::Snapshot is empty (total == 0) - upstream daily_picks.php returned no picks')
    " || { echo "::error::Daily picks snapshot failed or empty. Raw: $RESULT"; exit 1; }

That is a correct hard failure: the upstream had no picks at those moments, and the job did not write an empty
snapshot over a good one. The subsequent #180 dispatch succeeded (`Snapshot time: 2026-12-09 10:52:45`), and the
nightly schedule has been green for six consecutive days.

## Security note (not mine to fix, flagged)
The snapshot URL embeds a literal API key (`key=livetrader2026`) in a public workflow. It should be a repo secret;
until it is rotated server-side, treat it as public.
