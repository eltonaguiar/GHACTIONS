# discord-bot — COST_DEFECT

**Run:** 48128381482 (schedule, 2026-12-08T18:17:20Z)
**Evidence:** gx10 retained log archive (redacted summary — no raw secrets committed)
**Verdict:** Persistent Discord bot running on hosted Ubuntu runners burns 11,338 min (7.2% of fleet, avg 343.6 min/run, 0% fail rate).
**Cause:** Long-running daemon executed inside GitHub Actions hosted runners on a 6-hour cron.
**Fix:** Move bot hosting to gx10-c9b9 systemd service and retire hosted cron.
**Re-verify:** Next window shows 0 hosted runner minutes for discord-bot.yml.

## Log evidence

```
Usage CSV (2026-12): 33 runs, 11,338 total min, avg 343.6 min/run, 0.00% failure rate.
```

## Side effects observed

- [ ] verified post-merge validation run (pending merge of linked fix PR)
