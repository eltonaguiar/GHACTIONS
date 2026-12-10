# 2026-12-10T07:55Z — `Total Scans: 133` was counting winners. The scanner has produced nothing in 17 of 20 scans.

## The root cause, from the code

`findcryptopairs/api/meme_scanner.php`, `_mc_action_stats`:

```sql
SELECT COUNT(*) as total_signals, ...
       COUNT(DISTINCT scan_id) as total_scans,
       MAX(created_at)      as last_scan
FROM mc_winners
```

and `_mc_action_scan` only writes to `mc_winners` above a score gate:

```php
foreach ($scored as $s) {
    if ($s['score'] < 70) continue;                    // line 421
    ...
    $conn->query($sql);                                // line 430 - return never checked
    $saved++;
}
foreach ($scored as $s) { $conn->query($sql_log); }    // line 450 - mc_scan_log, read by nobody
```

Every analysed pair **is** recorded in `mc_scan_log`. No counter reads it.

So `total_scans` means **"scans that produced at least one score >= 70"** and `last_scan` means **"when a winner was last
recorded"**. When the market yields nothing above 70, both freeze while the scan runs perfectly - which is exactly the
"green scan, nothing persisted" I could only describe as an anomaly in the last two cycles.

## Measured (`action=scan_log`, 07:49-07:50Z)

```
Scans recorded (last 20): 20  | with >=1 winner: 3
Latest scan: 2026-12-10 07:49:27  (12 pairs, winners 0)
Best score in the latest scan: 68 (signal threshold 70)
```

Against `total_scans = 133` at the same moment. **17 of the last 20 scans produced no winner, and the best score seen is 68
against a 70 gate.** The scanner is not failing - it is finding nothing it is willing to emit.

## Fixed (PR #1932, validated on main run 48498903520)

- Relabelled the log to what the API measures: `Scans with >=1 winner (API total_scans)`, `Last winner recorded (API
  last_scan)`.
- New step **Report true scan activity** reads `action=scan_log` and prints scans recorded, how many produced a winner, the
  latest scan, and the best score; below the 70 gate it emits
  `::warning title=scanner produced no signal::`.

Live on `main`:

```
Scans with >=1 winner (API total_scans): 133
Last winner recorded (API last_scan): 2026-12-10 06:52:40
Scans recorded (last 20): 20  | with >=1 winner: 3
Latest scan: 2026-12-10 07:49:27  (12 pairs, winners 0)
Best score in the latest scan: 68 (signal threshold 70)
```

## Not shipped, and why

Two genuine API defects were found and deliberately **not** patched:

1. `total_scans` / `last_scan` should come from `mc_scan_log`.
2. `$conn->query()` at lines 430 and 450 discards its result, so a failed INSERT still returns `ok: true` and still
   increments `winners_saved`.

`meme_scanner.php` **is not deployed by any workflow** - step 2 of `meme-scanner-v2.yml` uploads `meme_scanner_fixed.php`
only - so a repo edit would not reach the server, and the loop's rule is no fix without a validation run. These need a
deploy path first; the fix is two lines and a `deploy` step.

## What this means for the numbers on the page

`/audit` and the scanner's own stats share `total_scans`, `last_scan`, `total_signals` and `overall_win_rate`. Given 3 of 20
scans produce a winner and the best score is below the emission threshold, those figures describe **the subset that
qualified**, not the scanning activity - and `153-156 signals / 4.6% win rate` is the record of a scanner that has been
silent for most of its recent life.
