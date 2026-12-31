# copy-trader-forward-test - SILENT_FAILURE

**Run:** 52949310922 (schedule, 3c491c0a, 2026-12-31T10:36:50Z, attempt 1, conclusion `success`)

**Evidence:** whole-run log zip, ANSI-stripped, 1494 lines across 16 job-log files

**Verdict:** the job is green but nothing was resolved: 422 distinct "Could not fetch price" warnings and "Done: 0/211 picks resolved, 0 stale closed rows migrated, 0 archived entries updated". The only writes are the unchanged pick files, then a push.

**Cause:** every price lookup for every open pick failed (Binance futures disabled for the session: BINANCE_FUTURES_DISABLED=True; the remaining lookups returned no price), and the resolver treats an unresolvable pick as "still open", exiting 0.

**Fix:** none yet - needs a working price source or a non-zero exit when 0/211 resolve because no price was fetchable.

**Re-verify:** resolved count must move above 0, or the step must fail when no price can be fetched.

## Log evidence (verbatim)

```
2026-12-31T10:38:01.1267709Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
2026-12-31T10:38:04.4296283Z 2026-12-31T10:38:04 [WARNING] Could not fetch price for PENDLEUSDT
2026-12-31T10:48:00.1161318Z 2026-12-31T10:48:00 [INFO] Done: 0/211 picks resolved, 0 stale closed rows migrated, 0 archived entries updated across 4 files
```

## Side effects observed

- [x] 0/211 resolved
- [x] 422 price fetch warnings
- [x] 4 pick files rewritten unchanged and pushed

## Next run must show

A run with a non-zero resolved count, or an explicit failure instead of a no-op green.
