# Review: update-creator-news

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48400140189 (#2394, schedule, main, 2026-12-09T20:39Z)
**Verdict: SILENT_FAILURE - the job did nothing because its server was unreachable, and it exited 0**

## Evidence
    elif grep -q '"error":"curl failed' /tmp/result.json; then
      echo " News aggregation skipped: server unreachable"
    ...
    News aggregation skipped: server unreachable

5,160 chars total: the entire run is the skip. Four distinct skip branches exist in the script (missing DB credentials,
server unreachable, aggregation failed, and one more), and every one of them prints and continues.

## Why it is a silent failure
"Server unreachable" is not a design decision - it is a dependency being down. The workflow deliberately cannot tell the
difference between "nothing to aggregate today" and "the aggregator is offline", because both produce the same green badge
and a one-line echo.

## Recommendation
Distinguish the branches by exit code: a missing-credentials branch may warn and exit 0; an unreachable-server branch should
`::error` and exit non-zero, or at minimum emit a `::warning` annotation so it surfaces in the run summary.
