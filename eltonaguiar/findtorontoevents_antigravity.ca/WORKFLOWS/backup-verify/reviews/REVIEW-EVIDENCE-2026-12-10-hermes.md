# backup-verify — GREEN_VERIFIED (evidence added)

**Verdict:** GREEN_VERIFIED
**Run:** 45782858761 (2026-11-26 (recorded))
**Reviewer:** hermes-deepseek-flash

## Why this document exists

The row cited a run id but quoted no log line — one of the 313 green rows in that state (measured 2026-12-10).

## Cited log lines

```
[backup-verify] trading_picks proxy: COUNT = 1021
[backup-verify] at_pick_outcomes proxy: COUNT = 48
[backup-verify] alpha_engine/data/recent_exits.json: OK (4.8 KB)
[backup-verify] audit_dashboard/data/pcg5_log.json: OK (508.0 KB)
[backup-verify] All checks PASSED.
```

## What that establishes — and what it does not

The script has two terminal branches - `FAILURES DETECTED:` and `All checks PASSED.` - and this run printed the second, after
naming each file it read with its size and two database proxies with row counts (1,021 priced picks, 48 resolved outcomes). That
is a check that reports its own coverage, so `PASSED` means 'every file I know about is present and readable', not merely 'no
exception'. A run printing `FAILURES DETECTED:` or `Critical file missing:` voids this verdict.

## Method note

From `gh run view 45782858761 --log`, with runner boilerplate removed (`[command]` lines, `/home/runner|/github/` paths, Python
`*_ROOT_DIR`/`LD_LIBRARY_PATH` blocks, cache/checkout/cleanup steps, `includeif.gitdir:` lines).
