# daily-miracle-scan — GREEN_VERIFIED (was SILENT_FAILURE)

**Verdict:** GREEN_VERIFIED
**Runs that decide it:** 48183150280 (the mask), 48334033910 (the gate firing), 48488609737 (today, healthy)
**Reviewer:** hermes-deepseek-flash

## The mask, in one payload

Run `48183150280` (2026-12-08T23:05Z, `success`) printed:

```
{"ok":true,"elapsed":"0.06s","steps":["Schema: FAILED","Resolve: FAILED","Learning: FAILED",
 "Scanner: FAILED","Dashboard: FAILED"]}

=== Scan completed successfully ===
  Schema: FAILED
  ...
```

Every one of the five sub-API calls failed, and the workflow's own parser printed **"Scan completed successfully"** and
exited 0. The old parser had no `FAILED` detection — that is the SILENT_FAILURE the sheet recorded, and it is worse than
"scanned=66 signals=0": on that day the pipeline did not run at all.

## The fix, proven by contrast on the same payload

Run `48334033910` (2026-12-09T15:15Z) received the same all-FAILED body and the current parser rejected it:

```
##[error]Scan reported ok but 5 step(s) FAILED: ['Schema: FAILED', 'Resolve: FAILED', 'Learning: FAILED',
         'Scanner: FAILED', 'Dashboard: FAILED']
##[error]Daily scan failed, had FAILED steps, or response was unparseable
```

Same input, opposite conclusion. The gate now exists:

```python
failed = [s for s in steps if 'FAILED' in str(s)]
if d.get('ok') and failed: print(f'::error::... {len(failed)} step(s) FAILED: {failed}'); sys.exit(1)
```

and the step ends with `|| { echo "::error::Daily scan failed, had FAILED steps, or response was unparseable"; exit 1; }`.

## Today, healthy

Run `48488609737` (2026-12-10T06:35Z, `success`):

```
{"ok":true,"elapsed":"10.57s","steps":["Schema: OK","Resolve: W:0 L:0 E:0 pending:0",
 "Learning: 8 strategy adjustments made","Scanner: scanned=66 signals=0 saved=0 time=9.9s",
 "Dashboard: total=249 today=0 win_rate=5.65% PF=0.1826"]}
```

All five steps pass the gate's own test (none contains FAILED), the scan really ran (66 tickers in 9.9 s), schema and
resolve succeeded, learning made 8 adjustments.

## What `scanner signals=0` actually means — not a workflow defect

`scanner2.php` only returns a pick when a strategy's entry condition is satisfied (e.g. `calc_zscore(...) <= -1.8` for mean
reversion, `gap_pct >= 4-5%` for the gap strategies, `vol_ratio >= 1.8-3`, five-day return >= 5-8%). Sixty-six scans with
zero passes means no setup qualified that day - a **product** outcome, not a pipeline failure, and the workflow reports it
plainly rather than hiding it.

It is still worth recording as a product finding: `Dashboard: total=249 today=0 win_rate=5.65% PF=0.1826` has been
**identical across runs 48427104425 (12-09 23:06Z) and 48488609737 (12-10 06:35Z)** - no new picks saved, and the record
over 249 picks is 5.65% win rate at PF 0.18. The scanner is running, finding nothing, and its historical book is bad. That
belongs to the strategy, not to this workflow's verdict.

## What the next run must show

All five steps without `FAILED`, a parse that survives, and `Schema: OK` / `Resolve:` present. If a body with `FAILED`
steps again exits 0, this verdict is void.
