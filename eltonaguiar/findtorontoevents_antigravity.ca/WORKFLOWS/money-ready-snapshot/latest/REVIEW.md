# money-ready-snapshot — RED

**Run:** 48159745867 (schedule, 2026-12-08T21:10:00Z)
**Evidence:** gx10 retained log archive (redacted summary — no raw secrets committed)
**Verdict:** Failed in 6m40s on main push/rebase contention under a 10m job timeout.
**Cause:** safe_commit_push.sh ran rebase/merge mode without SAFE_COMMIT_INDEX_ONLY=1 under tight 10m timeout.
**Fix:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1670 (f21dbb3912d)
**Re-verify:** Post-merge run completes push cleanly under 15m timeout with SAFE_COMMIT_INDEX_ONLY=1.

## Log evidence

```
Run 48159745867 job 147808760790: 'Rebase failed or timed out, trying merge strategy... Error: Process completed with exit code 1.'
```

## Side effects observed

- [ ] verified post-merge validation run (pending merge of linked fix PR)
