# mysql-trading-sync — SILENT_FAILURE

**Run:** 48148328941 (schedule, 2026-12-08T19:58:00Z)
**Evidence:** gx10 retained log archive (redacted summary — no raw secrets committed)
**Verdict:** Green run with 30 asset_class_mismatch findings from stale CRYPTO reclassification.
**Cause:** alpha_engine/mysql_trading_sync.py misclassified non-crypto symbols as CRYPTO during sync.
**Fix:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1670 (efbfc8975b0)
**Re-verify:** Next post-merge run shows 0 asset_class_mismatch findings in tracker DB.

## Log evidence

```
30x asset_class_mismatch findings in run 48148328941; 4/4 regression tests pass in PR #1670.
```

## Side effects observed

- [ ] verified post-merge validation run (pending merge of linked fix PR)
