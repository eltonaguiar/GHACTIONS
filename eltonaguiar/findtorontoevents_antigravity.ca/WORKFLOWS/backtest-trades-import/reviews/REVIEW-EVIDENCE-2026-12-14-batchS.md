# backtest-trades-import — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49070654358 (schedule, 2026-12-13T05:14:57Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T03:45Z

## Cited log lines

```
2026-12-13T05:16:18.3111195Z after : max(id)=36336626
2026-12-13T05:16:18.3112091Z delta:  1 rows (marker max)
2026-12-13T05:16:18.3113014Z OK — import step completed and table is readable
```

## What this establishes

The importer read the table before and after the load and found the marker advanced by exactly one row (36336625 -> 36336626), then asserted the table is still readable. This is a real write, not a badge.

## Caveat

None beyond the above.

## Method

Run id resolved from this workflow's own `/actions/workflows/backtest-trades-import.yml/runs?branch=main&event=schedule` endpoint — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring after ANSI stripping; executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing, so no line here is source code printed into the log.
