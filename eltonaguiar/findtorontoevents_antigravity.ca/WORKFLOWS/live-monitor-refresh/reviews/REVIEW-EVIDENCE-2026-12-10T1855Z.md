# live-monitor-refresh — RED (live outage, run 48620518706)

**Verdict: RED**  
The hour's price fetch is 403 because `SM_ADMIN_KEY` resolves empty (#2090), so the monitor cannot
price the book; every downstream step is skipped and the gate fails. Third consecutive hourly red
(16:46Z, 17:46Z, 18:48Z).

## Run under review

- run id: `48620518706`  event: `schedule`  branch: `main`  conclusion: `failure`
- created `2026-12-10T18:48:12Z`; job `live-refresh` → failure at step 2, job `hour-learning` → success

## Cited log (verbatim, timestamped)

```
2026-12-10T18:48:16.0921230Z curl: (22) The requested URL returned error: 403
2026-12-10T18:48:16.0967490Z ##[error]live_prices.php did not answer - the monitor cannot price the book
2026-12-10T18:48:16.0983533Z ##[error]Process completed with exit code 1.
2026-12-10T18:48:16.1352694Z ##[error]Fetch live prices concluded 'failure' - its output for this hour is missing
2026-12-10T18:48:16.1370574Z ##[error]Recalculate Kelly fractions concluded 'skipped' - its output for this hour is missing
2026-12-10T18:48:16.1375133Z ##[error]Portfolio summary concluded 'skipped' - its output for this hour is missing
```

## Second, silent half of the same run

`hour-learning` concluded **success** while printing the cause:

```
2026-12-10T18:48:16.1036925Z Learning: Invalid admin key
2026-12-10T18:48:16.3455039Z Apply: Invalid admin key
```

So the learning/apply path is now a committed no-op that reports green — the same empty secret,
in a job the red-badge review of 16:46Z recorded as "success". A job that prints "Invalid admin
key" and exits 0 is a silent failure, not a success.

## What would make this green

`secrets.SM_ADMIN_KEY` resolving to the live value — PR #2097 points the 14 workflows at the
existing `LIVE_MONITOR_KEY`; until it merges, expect red at every `:46`. Fix body: #2090.
