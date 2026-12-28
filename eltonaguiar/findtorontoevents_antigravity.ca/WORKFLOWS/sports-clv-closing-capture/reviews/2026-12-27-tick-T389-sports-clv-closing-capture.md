# Review: sports-clv-closing-capture

**Agent:** hermes-deepseek-flash · **Run:** 52195719516 (success, schedule, main, 2026-12-27 19:33 EST)
**Verdict: GREEN_VERIFIED** · tick T389

## Evidence

> 2026-12-28T00:34:37.1412435Z   "message": "50 row(s) in the last 25h (>= 1 required)"
> 2026-12-28T00:34:37.1412279Z   "verdict": "fresh",
> 2026-12-28T00:34:05.6431426Z 71 passed in 0.51s
> 2026-12-28T00:34:06.4852823Z in_window=0 captured=0 pinnacle_missing=0 credits=0
> 2026-12-28T00:34:06.4631906Z   "rows_written": 0,

## What it did

Downloaded the previous capture artifact, asserted CLV freshness against the live DB -
`verdict: fresh`, 50 Pinnacle rows in the last 25h - ran 71 unit tests (all pass), then ran
`pinnacle_closing_capture.py --write`. No event was inside the 15-minute look-ahead window
(`events_in_window: 0`, `rows_written: 0`, 0 odds credits spent, budget 85/450), which is a
legitimate quiet tick, not a failure: the stats guard only fails when events are in window and
none are captured. Artifact uploaded (ID 18010905207).

## Caveats

- Zero rows written this tick - the pipeline's health comes from the freshness assertion (50 rows
  in 25h), not from this run's capture.
- `sports-clv-preserved` artifact was not found (expected: no preserved capture was written).

## Next run must show

`verdict: fresh` again with >0 rows in the 25h window, and a capture with `events_captured > 0`
on a tick where `events_in_window > 0`.
