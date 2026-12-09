# The estate's most expensive single run produces a file nothing reads — 2026-12-09 (wakeup 113)

`2hour_challenge.yml` is the largest per-run cost in the estate: **122.2 min/run** (733 min over 6 runs in the usage
window), weekdays at 12:05 UTC. It is not an accident — the workflow carries a 150-minute timeout because
`real_2hour_challenge.py` runs a genuine 120-minute live loop polling every 60 s. Built deliberately.

**Its entire output has no consumer.**

## Verified four ways
1. **The output is real and fresh.** `REAL_CHALLENGE_RESULTS.json` on `main` carries its own
   `timestamp: 2026-12-08T14:21:56` — 2 h 16 m after the 12:05 cron, exactly the documented runtime. So the pipeline
   works end to end and commits on schedule.
2. **Nothing in the repo reads it.** The string `REAL_CHALLENGE_RESULTS` occurs in **exactly one file** in a full
   checkout of the tree — `real_2hour_challenge.py`, the writer itself. No HTML, JS, PHP or Python consumer.
3. **It is not published.** `404` at `findtorontoevents.ca/REAL_CHALLENGE_RESULTS.json`,
   `/REAL_CHALLENGE_FINAL.md`, `/2hour_challenge/` and `/audit/REAL_CHALLENGE_RESULTS.json`.
4. **The wiring is duplicated.** `real_2hour_challenge.yml` (workflow_dispatch only, **0 runs**) executes the same
   script and commits the same two files. Two entry points, one output, no consumer.

## Cost
~21 weekday runs × 122.2 min ≈ **43 runner-hours per month** producing two files that are read by nothing and served
nowhere. For scale: that is roughly one sixth of the whole estate's monthly minutes spent on a single unread artifact.

## Why this is reported and not changed
The 120-minute loop is an intentional product — the timeout comment records that a 30-minute cap killed run #141.
Deleting it would remove a capability the owner chose to build, and wiring a page is a product decision. So this is
**three options, not an edit**:

| option | effect | effort |
|---|---|---|
| **Wire a consumer** — render `REAL_CHALLENGE_RESULTS.json` on a page or the `/audit` payload | turns 43 h/month into something visible; the data is already fresh daily | needs a page/endpoint decision |
| **Cut the cadence** — weekday → weekly cron | keeps the challenge, saves ~35 h/month | one line |
| **Delete `real_2hour_challenge.yml`** | removes a never-run duplicate that can double-commit the same files | one file |

The third is unambiguous and was deliberately left undone: removing someone's dispatch entry point is their call,
not mine, even when it has never been used.

## Rule this adds
*Cost without a consumer is not a cost defect you can fix by optimising the code — it is a question about whether the
output should exist.* Report it as `COST_DEFECT` with the consumer count, not as a failure.
