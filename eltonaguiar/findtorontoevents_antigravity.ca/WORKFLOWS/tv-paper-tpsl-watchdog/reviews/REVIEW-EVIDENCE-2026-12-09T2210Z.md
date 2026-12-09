# tv-paper-tpsl-watchdog — BY_DESIGN (standby, with no producer)

**Run:** 48396217457 (2026-12-09T20:18Z, `schedule`, `main`, conclusion: success)
**Verdict changed:** GREEN_VERIFIED -> BY_DESIGN. The run is green and does nothing, because its input does not exist.

## Cited log

```
Successfully set up CPython (3.11.18)
No positions snapshot yet — watchdog in standby mode.
Upstream agent with TV desktop access must produce this file.
```

## Why not GREEN_VERIFIED

GREEN_VERIFIED requires a real side effect. This run's entire output is the sentence saying it has nothing to
watch: there is no snapshot file, so there are no positions, so the trailing-stop watchdog has nothing to trail.
The workflow is honest about it — that sentence is better than most silent failures in this corpus — but
"honest no-op" is `BY_DESIGN`, not `GREEN_VERIFIED`.

## The cadence question

Live cron is `11 * * * *` (24/day). The YAML carries a 2026-12-09 note recording that it *was* `11,41 * * * *`
(48/day) while the inline label claimed "Every 15 min", that 77 runs in 24h cost ~50 min of runner time and were
"every one a standby no-op", and that it was cut to hourly. That is the right decision made with the right
measurement — and it is still 24 runs/day watching a file that has never been produced.

## What would make this green

The upstream TradingView-desktop agent writing the positions snapshot. Until then, 24 runs/day is the cost of
being ready, and it should be described as standby rather than verified. If the producer is abandoned, disable
this rather than run it hourly forever.

## What the next run must show

Either `watchdog in standby mode` (current, honest) or an actual positions file with trail updates. A green run
with no snapshot is not evidence the watchdog works.
