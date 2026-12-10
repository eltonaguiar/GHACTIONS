# meme-scanner-v2 - evidence review 2026-12-10 (supersedes the defect verdicts)

**Verdict: GREEN_VERIFIED**
**confidence HIGH for the workflow; the scanner's own output is a separate, measured negative.**

## Why the verdict moved

Closed issue #1879 with a promotion by a peer (`b0474728`) whose evidence I re-verified rather than inherited. The
defects that produced SILENT_FAILURE are gone:

| defect | evidence it is fixed |
|---|---|
| freshness gate read `data_freshness`, a key the deployed API never emits | the step derives age from `last_scan`; run `48494947380` logged `Data Age: 30 min since last_scan ... FRESH` |
| the freshness error was scoped to a cron string that no longer existed | the verdict keys on `steps.scan.outcome`, not `github.event.schedule` |
| `Scan meme coins` could report success without the counter moving | run `48497186213` logged `total_scans: before=133 after=133 (scan step: success)` and emitted the `::warning`; the instrumentation exists |

All scheduled runs since 05:19Z are green.

## The promotion's own reading needs one correction

The note says "stats advanced to total_signals 156 / total_scans 133 / last_scan 06:52:40". Measured 2026-12-10T07:50Z
against `action=scan_log` and the PHP source: `_mc_action_stats` computes `total_scans` as
`COUNT(DISTINCT scan_id) FROM mc_winners`, and the scan only inserts into `mc_winners` when a pair scores >= 70, so those
three numbers track **winners**, not scans:

```
Scans recorded (last 20): 20  | with >=1 winner: 3
Latest scan: 2026-12-10 07:49:27  (12 pairs, winners 0)
Best score in the latest scan: 68 (signal threshold 70)
```

`total_scans = 133` describes 133 winner-producing scans, not 133 scans. That does not change this workflow's verdict - it
is green and now reports the difference itself (PR #1932) - but the numbers must not be read as scan activity.

## What the next run must show

`Scans with >=1 winner (API total_scans)` and `Scans recorded (last N)` printed separately, `Data Freshness: FRESH`, and no
`::error title=scan succeeded but the ledger did not advance::`.

## Provenance

- runs read: `48494947380` (scheduled, `Data Age: 30 min ... FRESH`), `48497186213` (dispatch, `before=133 after=133` +
  annotation), `48498903520` (post-#1932, `Scans recorded (last 20): 20 | with >=1 winner: 3`)
- code read: `findcryptopairs/api/meme_scanner.php` lines 421/430/450 and `_mc_action_stats`
- live payload: `action=scan_log`, 2026-12-10T07:50Z
- the PHP counters themselves are **still wrong** and **not deployed** by any workflow - see
  `reports/total-scans-measured-winners-not-scans-2026-12-10T0755Z.md`
