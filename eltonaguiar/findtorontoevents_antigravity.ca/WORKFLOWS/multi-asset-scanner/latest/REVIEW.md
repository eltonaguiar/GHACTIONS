# multi-asset-scanner - GREEN_VERIFIED

**Run:** 52950560428 (schedule, 578f9ac4, 2026-12-31T10:46:00Z, attempt 1, conclusion `success`)

**Evidence:** whole-run log zip, ANSI-stripped, 1716 lines across 17 job-log files

**Verdict:** all scanners ran and their output was saved and pushed: 13 multi-asset picks, 4 CTA picks, a 50-entry leaderboard, then commit a7573f7f pushed on attempt 1. One rebase pull failed on unstaged changes but the script recovered and pushed.

**Cause:** normal operation; a transient rebase error ("You have unstaged changes") was handled by the recovery path

**Fix:** none needed

**Re-verify:** the unstaged-changes rebase warning keeps recovering instead of dropping the commit.

## Log evidence (verbatim)

```
2026-12-31T10:47:52.1985070Z   [OK] Saved 13 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/copy_trader_intel/data/multi_asset_picks.json
2026-12-31T10:47:53.6942285Z [CTA] Saved 4 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/copy_trader_intel/data/cta_picks.json
2026-12-31T10:47:53.8003750Z   [OK] Saved leaderboard (50 entries) -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/copy_trader_intel/data/leaderboard.json
2026-12-31T10:47:54.5884837Z error: cannot pull with rebase: You have unstaged changes.
2026-12-31T10:47:54.5929539Z ##[warning]rebase pull failed on attempt 1 — recovering
2026-12-31T10:47:54.5297334Z [main a7573f7f] Auto-update 2026-12-31 10:47 UTC [skip ci]
2026-12-31T10:48:03.1762192Z Pushed successfully on attempt 1
```

## Side effects observed

- [x] picks, CTA picks, leaderboard, active picks written
- [x] commit pushed to main
- [x] quality monitor flagged 17 of 55 picks (report only, does not fail)

## Next run must show

Same saved counts plus a clean (or recovered) push.
