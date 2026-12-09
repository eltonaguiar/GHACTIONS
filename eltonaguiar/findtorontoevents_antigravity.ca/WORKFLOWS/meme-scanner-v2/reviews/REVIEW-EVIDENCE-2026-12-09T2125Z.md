# meme-scanner-v2 — SILENT_FAILURE (was GREEN_VERIFIED)

**Run:** 48395660326 (2026-12-09, `main`, conclusion: success)
**Verdict changed:** GREEN_VERIFIED -> SILENT_FAILURE. The busiest workflow in the corpus (1,174 runs in the
window, ~96/day) reports a critical condition and exits 0.

## Cited log

```
=== Meme Scanner Statistics ===
Total Signals: 152
Win Rate: 4.6%
Avg P&L: -0.43723026315789487%
Unique Pairs: 32
Total Scans: 129
Data Freshness: CRITICAL
Last Scan: 2026-12-09 08:21:18
```

The scanner's own report says **`Data Freshness: CRITICAL`**, a 4.6% win rate over 152 signals and a negative
average P&L. The job concludes success.

## Why nothing fires

Two mechanisms, both in the workflow:

1. The stats step prints those numbers and never tests them:
   ```
   " || echo "Stats output: $RESULT"
   ```
   Every call in the job is wrapped that way, so a failed call or an unparseable response is echoed and the
   step still exits 0.
2. The only alerting step is conditional on the run failing:
   ```yaml
   - name: Alert on issues
     if: failure()
   ```
   A response that says `CRITICAL` but parses successfully **never reaches it** — the alert path is wired to
   the one case this workflow cannot produce while its inputs degrade.

## Impact, stated as a number

152 signals with a 4.6% win rate and −0.437% average P&L are being emitted from data the scanner itself marks
CRITICAL. At ~96 runs/day this is the highest-frequency source in the repo; whatever consumes those signals
sees a green workflow behind them.

## The fix, in the workflow

Fail (or alert) when the `Data Freshness` field is not OK, and drop the blanket `|| echo` on the stats call so
an unparseable response is a failure. Both are one-line changes; neither needs the server touched.

## What the next run must show

Either `Data Freshness: OK`, or a red run naming the staleness. A green run that prints CRITICAL is the defect.
