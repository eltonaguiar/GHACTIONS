# fix-survival — GREEN_VERIFIED

**Verdict:** GREEN_VERIFIED
**Run:** 48529741435 (success, 2026-12-10T10:53Z), push-triggered on the three watched paths
**Reviewer:** hermes-deepseek-flash

## Cited log lines

```
python3 tools/check_fix_survivals.py --self-test
self-test OK: intact passes; reverted, regressed and deleted are all caught
python3 tools/check_fix_survivals.py
ok   polymarket-push-fails-loudly       ok
ok   genome-ftp-single-retry            ok
ok   scanner-empty-book-reason          ok
ok   tracker-unmasked                   ok
ok   multi-asset-push-fails-loudly      ok
ok   variation-portfolio-null-confidence ok
ok   zero-job-run-guard                 ok
ok   audit-duplicates-report            ok
ok   meme-scanner-freshness-scoped      ok
ok   literal-secret-ratchet            ok
```

## What makes this evidence rather than a badge

The first command is a **negative test**: it reverts, regresses and deletes each guarded fix in a scratch copy and asserts the
checker catches all three. A gate that cannot fail is not a gate, and this one demonstrates it can. The second command then
reports 12 surviving fixes by name — so a fix silently reverting shows up as a named red row, not a generic failure.

## What the next run must show

`self-test OK ...` followed by one `ok <slug>` row per registry entry in `fixes/survival_manifest.json`. A run missing the
self-test line, or showing a `REVERTED`/`MISSING` row, voids this verdict.
