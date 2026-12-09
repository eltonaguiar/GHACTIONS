# audit-dashboard: the schedule is not failing, it is late — 14/15 slots delivered

Measured 2026-12-09T20:10Z against `/actions/workflows/audit-dashboard.yml/runs?event=schedule`. The cron is
`10 */3 * * *`, so the expected slots are 00:10, 03:10, …, 21:10 UTC.

| slot (UTC) | run created | delay | conclusion |
|---|---|---|---|
| 12-08 00:10 | 00:35 | 25 min | success |
| 12-08 03:10 | 03:18 | 8 min | success |
| 12-08 06:10 | 06:25 | 15 min | success |
| 12-08 09:10 | 09:18 | 8 min | success |
| 12-08 12:10 | 12:21 | 11 min | cancelled |
| 12-08 15:10 | 15:16 | 6 min | **failure** |
| 12-08 18:10 | 18:19 | 9 min | success |
| 12-08 21:10 | 21:15 | 5 min | success |
| 12-09 00:10 | 00:36 | 26 min | success |
| 12-09 03:10 | 03:22 | 12 min | **failure** |
| 12-09 06:10 | 06:30 | 20 min | success |
| 12-09 09:10 | 09:22 | 12 min | **failure** |
| 12-09 12:10 | 12:26 | 16 min | success |
| 12-09 15:10 | 16:21 | **71 min** | success |
| 12-09 18:10 | — | — | **DROPPED** |

**14 of 15 slots produced a run** (93%). One slot was dropped outright; median delay 12 min, worst 71 min.

## What this corrects

While waiting on this workflow I described several slots as "dropped" — 19:10 and 21:10 among them. Those are
not slots: the schedule fires every three hours at `:10`, so the 19:10/21:10 expectation was mine, not GitHub's.
The honest statement is the table above: one real drop, one 71-minute delay, and three genuine failures out of
fourteen runs.

## Where the payload lag comes from

The audit page's "data from ~49 min ago" is this arithmetic, not a producer outage: up to 71 min of schedule
delay plus a job that itself runs 63–125 min. A page that quotes its payload age is correct; a page that does
not would look fresher than it is.

## What to watch instead of the schedule

Three of fourteen runs failed (21%) — the same order as the 10% measured over the last 100 main runs earlier
today. A failed deploy leaves the page stale even when the schedule fired on time, so the failure rate is the
number that matters, not slot delivery. The 71-minute delay is also the reason a fix to this workflow is hard to
observe: a commit at 15:30 cannot be tested until 16:21 at the earliest.

## Rule

Judge a scheduled workflow by `delivered / expected slots` and `failures / delivered runs` over a stated
window — separately. Conflating them turns ordinary scheduling latency into a phantom outage.
