# Review: sports-clv-closing-capture

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51963621204 (success, schedule, main, 2026-12-26 09:49 EST)
**Verdict: GREEN_VERIFIED (with caveats)** · workflow_state: active · batch 88 (T393)

## Evidence

> 59 passed in 0.41s
> in_window=0 captured=0 pinnacle_missing=0 credits=0
> "events_listed": 19,
> "rows_written": 0,
> "verdict": "fresh",
> "message": "10 row(s) in the last 25h (>= 1 required)"
> Artifact sports-clv-capture has been successfully uploaded! Final size is 515 bytes. Artifact ID is 17918106707

## What it did

Ran the offline self-test (59 tests passed), polled 19 listed events across NBA and NHL, captured 0 closing lines (none were inside the 15-minute look-ahead window), wrote 0 CLV rows, then the freshness job downloaded the report artifact and asserted the DB still has recent Pinnacle rows: 10 rows in the last 25h, verdict `fresh`. Artifact sports-clv-capture (515 B, sha256 28d3a569...) uploaded as ID 17918106707.

## Caveats

- Nothing was captured this tick: `events_in_window` 0, `events_captured` 0, `rows_written` 0. The success is the pipeline running cleanly, not a new closing line landed.
- Freshness passed but the newest row it found is 2026-12-26 03:38:23 - about 6h older than this 09:49 EST run - and `oldest_in_window` is 2026-12-25 16:57:02, so the book is thin (10 rows/25h).
- The workflow fires every ~10 min and is intermittently red: of its last 5 runs, 51962512327 and 51961393205 are failures, 51963621204 / 51960371752 / 51959162764 successes. The success/failure alternation is worth a follow-up if it persists.
- `THE_ODDS_API_KEY` credits used 64 of 450 - budget is healthy.

## Next run must show

At least one event inside the look-ahead window captured to a CLV row; a third consecutive 0-capture run would mean the schedule rarely lands near a tip-off.
