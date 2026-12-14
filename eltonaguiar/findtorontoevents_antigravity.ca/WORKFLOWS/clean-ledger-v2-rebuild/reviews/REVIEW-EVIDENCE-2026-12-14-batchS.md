# clean-ledger-v2-rebuild — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49185122110 (schedule, 2026-12-14T00:27:28Z, attempt 2)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T03:45Z

## Cited log lines

```
2026-12-14T00:58:20.9676295Z Duplicates removed: 23,798 / 128,714 (18.5%)
2026-12-14T00:58:21.3489037Z v2 rows=62724 max=2026-12-13 22:49:56 | source max=2026-12-13 22:49:56
```

## What this establishes

The rebuild read the live MySQL table, deduplicated 18.5% of 128,714 rows, rebuilt the v2 view (62,724 rows) and then independently verified that v2's newest resolved_at equals the source's newest resolved_at. That is a real, checked copy, not an exit-0 claim.

## Caveat

Attempt 1 of this run failed (the run list shows attempt 2 completed); 18.5% duplicate rate in the source ledger is high enough to distort any win-rate computed off it.

## Method

Run id resolved from this workflow's own `/actions/workflows/clean-ledger-v2-rebuild.yml/runs?branch=main&event=schedule` endpoint — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring after ANSI stripping; executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing, so no line here is source code printed into the log.
