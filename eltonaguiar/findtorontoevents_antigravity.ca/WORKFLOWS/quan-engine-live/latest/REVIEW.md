# quan-engine-live — RED

**Review:** 2026-12-12 04:08Z (live run + raw step log)
**Verdict:** RED — the scan completed but its results were never committed.
**Cited run:** 48927246466 (schedule, `main`, 2026-12-12T03:49:14Z, conclusion=failure, job `quan-engine`, failing step `Commit results`)

```
  FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase   (03:51:22→03:52:52)
Rebase failed or timed out, aborting rebase and trying merge strategy...  (→03:54:23)
WARNING: Merge pull also failed on attempt 1                             (→03:55:53)
 ! [rejected]          HEAD -> main (fetch first)                        (03:55:57)
ERROR: push budget of 270s exhausted after 1 attempt(s);
##[error]Process completed with exit code 1.
```

**Mechanism.** Same shared-helper defect as copy-trader-forward-test (run 48926651800): three 90 s
timeouts (deepen, rebase, merge) exhaust `safe_push.sh`'s 270 s budget, so only 1 of 8 attempts executes
and the push never succeeds. The scanner itself worked — candidates were evaluated and rejections logged
(`REJECTED — too correlated`, `Confidence 0.628 < threshold 0.792`); only the results commit failed.

**Next run must show:** the `Commit results` step ending `Pushed successfully on attempt 1`.
