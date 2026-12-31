# macd-rsi-m048-shadow-daily — PROVISIONAL_GREEN

**Run:** 52861425847 (schedule, e9357b5b, 2026-12-30T23:23:32Z, conclusion `success`)
**Evidence:** whole-run log zip, ANSI-stripped, 472 lines (one job: `shadow-emit`)
**Verdict:** PROVISIONAL_GREEN held — the shadow generator emitted zero picks and the push was a no-op, so the run proves nothing about the strategy's health.
**Cause:** `[shadow] generated 0 would-be pick(s)`; the picks file was absent from the working tree and the commit step left origin's copy, then found nothing to push. The log carries no data-source line, so "no signals today" and "silent data failure" are indistinguishable from this run.
**Fix:** none yet.
**Re-verify:** the next run must print a nonzero pick count or an explicit reason for zero (e.g. symbols fetched, no signal). A repeated `0 would-be pick(s)` across several days should be treated as a possible data failure, not calm markets.

## Log evidence (verbatim)

```
[shadow] generated 0 would-be pick(s)
##[warning]path missing from the working tree, leaving origin's version: verified_strategies/paper_pilot/macd_rsi_m048_shadow_picks.jsonl
origin/main already holds these file contents — nothing to push
##[warning]fetch of origin/main failed rc=124 after 45s (blobless (timed out), depth=1, GIT_NET_TIMEOUT=45s) on index-only attempt 1
```

The fetch timeout on attempt 1 recovered on attempt 2 (`fetched origin/main in 3s`), so it is not the cause of the no-op.

## Side effects observed

- [ ] commit / push (`origin/main already holds these file contents`)
- [ ] artifact
- [ ] picks written

## Next run must show

A pick count > 0, or a zero accompanied by per-symbol fetch output that explains it.
