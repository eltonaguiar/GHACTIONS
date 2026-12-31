# portfolio-tracker - SILENT_FAILURE

**Run:** 52946071711 (schedule, 162c5f9f, 2026-12-31T10:13:43Z, attempt 1, conclusion `success`)

**Evidence:** whole-run log zip, ANSI-stripped, 3562 lines across 12 job-log files

**Verdict:** the job is green but every price mark failed: 52 mark attempts, all skipped with HTTP 451, none updated. The tracker synced and pushed, but no position was priced in this run.

**Cause:** the price source returns HTTP 451 (geo-blocked) from the hosted runner for every symbol, including BTC-USD and ETH-USD; the script catches the error per symbol and exits 0.

**Fix:** none yet - needs a fallback price source or a non-zero exit when 0/N marks succeed.

**Re-verify:** at least one mark must update, or the step must fail loudly when all marks are skipped.

## Log evidence (verbatim)

```
2026-12-31T10:15:20.7267127Z   mark LINKUSDT: skipped (HTTPError: HTTP Error 451: )
2026-12-31T10:15:20.7270160Z   mark BTC-USD: skipped (HTTPError: HTTP Error 451: )
```

## Side effects observed

- [x] 52/52 marks skipped
- [x] commit pushed (rebased 3x)
- [x] no position was priced

## Next run must show

A run with N>0 marks updated, or an explicit failure when all marks are blocked.
