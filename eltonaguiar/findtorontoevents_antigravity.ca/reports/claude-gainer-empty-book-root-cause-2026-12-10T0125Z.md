# `claude-gainer-ml-live`: the empty book, closed with a cause and a fix

The corpus carried this row open across several cycles: the workflow runs every ~2 h, concludes success, and
`claude_live_picks.json` holds `picks: []` with 21 readers. It is no longer an open question.

## It was not staleness

At 01:07Z the file's `updated_at` read `2026-12-10T00:58:42Z` - nine minutes after the run that wrote it. The producer
runs and emits nothing.

## The cause, from run 48443444142

| quantity | value |
|---|---|
| coins with features | 340 |
| highest `pump_probability` | **0.474** (`CRWVB`, +101.3%) |
| `threshold` | 0.65 |
| `sell_threshold` = `max(threshold - 0.05, 0.15)` | **0.60** |
| `RELATIVE_RANKING_FLOOR` (the fallback) | **0.50** |

`candidates = [c for c in ranked if p >= 0.60]` is empty; the relative-ranking fallback filters at `p >= 0.50` and is
**also** empty because the best coin is 0.474; `generate_picks` returns `[]`. The run then logs
`[PICKS] 0 new picks (0 total)` and exits 0.

**This is a fix that re-broke itself.** `live_scanner.py:114` reads *"Adaptive Threshold (v1.5: rebalanced - v1.4 was
unreachable, 0 picks for 12 days)"* and `:116` *"model max output ~25%, old 0.55+0.10=0.65 was impossible"*. The fallback
added to prevent a recurrence was then "raised from 0.15" to `0.50` (line 121) - back above the attainable range. A
threshold above the model's ceiling cannot be rescued by a fallback that sits above it too.

## The fix, and what it deliberately does not do

Thresholds are untouched: choosing them is a strategy decision with money implications, not a bug fix. What changed is
that the emptiness is now legible, in two places:

1. `generate_picks` emits a warning naming the sell threshold, the floor, and the observed maximum.
2. `claude_live_picks.json` gains `top_probability`, `relative_floor`, `empty_reason`.

## Verified on a real run, not asserted

PR **#1857**, merged as `638f732d4c47`. Validation run **`48446162076`** dispatched on the branch before merge:

```
##[warning]nothing reached the sell threshold 0.60 or the relative floor 0.50; the highest probability across 342 ranked coins was 0.466
##[warning]all 342 ranked coins below the relative floor 0.50 (highest 0.466) - the threshold is above the model's attainable range, so no scan can produce a pick until one of them changes
[PICKS] 0 new picks (0 total)
```

and the branch's committed file carried:

```
top_probability: 0.4659   relative_floor: 0.5
empty_reason: all 342 ranked coins below the relative floor 0.50 (highest 0.466) - ...
```

(GitHub renders `::warning` as `##[warning]` in the log; a grep for the literal `::warning` finds nothing, which is the
same read-the-wrong-layer trap this corpus keeps recording.)

## What remains open, stated plainly

The workflow still produces no picks. It now says so. Making it produce picks requires choosing a threshold the model
can reach - 0.466 is the observed ceiling today - and that choice belongs to whoever owns the strategy, with the
consequence that every pick below 0.50 is a pick the previous configuration was designed to reject.
