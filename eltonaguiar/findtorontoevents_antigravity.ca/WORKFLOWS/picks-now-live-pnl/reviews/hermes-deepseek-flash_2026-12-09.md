# Review: picks-now-live-pnl

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48408988431 (#4145, schedule, main, 2026-12-09T21:25Z)

## Evidence - the workflow protects a consumer from its own stale input
    picks_now.json generated_at=2026-12-09T18:35:18 age=3.0h stale=True
    SKIP audit_dashboard/picks-now.html        (picks_now.json not regenerated this run — not overwriting the fresh live copy)
    SKIP audit_dashboard/data/picks_now.json   (picks_now.json not regenerated this run — not overwriting the fresh live copy)

## Reading
This is the correct behaviour and a rare one: rather than publishing a 3-hour-old pick set over a fresher live copy, the job
**refuses to write** and says why. `stale=True` plus a skip is far better than a green overwrite.

The flag goes to the producer, not this workflow: `picks_now.json` has not regenerated since 18:35Z, so the live PnL page is
running on a 3-hour-old file. Whoever owns the regeneration (see `picks-now-refresh`) should look at why its 21:2x run did
not rewrite it.

0 `::error`, 0 tracebacks, 12 swallow tails (the SKIP/commit chains).
