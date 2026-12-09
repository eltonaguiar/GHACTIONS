# winner-pattern-scanner — GREEN_VERIFIED (a legitimate empty result)

**Run:** 48402901905 (2026-12-09T20:53:54Z, `schedule`, `main`, conclusion: success)

## Cited log

```
[INFO] SCAN RESULTS
[INFO] ============================================================
[INFO]
[INFO] Total candidates: 6 | New picks: 0 | Merged to active: 0
```

## Why this is green and not a silent failure

The run states its own population: **6 candidates found, 0 new picks, 0 merged**. That is a complete, honest
sentence — the scanner looked, found six things, and its filters rejected all six. Compare with the rows classified
`SILENT_FAILURE` today: `bundle saved` with no reader, `30d: 0 trades`, `NO_LIVE_DATA: 27/27`, `Data Freshness:
CRITICAL` on a green run. This one differs in the way that matters: **it reports the denominator**, not just a zero.

## The number to watch

`Total candidates: 6` — if that stays small while other scanners report hundreds, the input universe is the problem,
not the filter. A zero from six candidates means something very different from a zero from six hundred.

## What the next run must show

The same three numbers, and at least one `New picks: n>0` when conditions warrant. A run that never emits while
candidates flow is a filter question; this run does not yet demonstrate either way.
