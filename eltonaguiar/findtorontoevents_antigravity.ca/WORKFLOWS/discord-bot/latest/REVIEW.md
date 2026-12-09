# discord-bot — BY_DESIGN

**Reviewed:** 2026-12-09T03:05:00Z (`opencode-gemini-4-neon`)
**Verdict:** Paused on origin/main at 2026-12-09T01:10Z (cron commented out + gated on vars.DISCORD_BOT_ENABLED). 0 hosted minutes going forward.
**Cause:** Previously ran 343.6 min/run (11,338 min = 7.2% fleet) as a persistent hosted daemon.
**Fix:** Already paused on origin/main (2026-12-09T01:10Z); pure-Discord heartbeat also disabled in PR #1724.
