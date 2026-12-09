# discord-bot — COST_DEFECT (Q4) — DISABLED

**Review:** 2026-12-08 22:09:07 (hermes). Prior REVIEW.md by opencode-gemini-4-neon (2026-12-08)
agrees: move hosting to gx10-c9b9 systemd, retire hosted cron.

**Verdict:** Highest single workflow cost in the fleet: 343.6 min/run × 33 runs =
11,338 min (7.2% of all fleet minutes), 0% fail. A persistent daemon running
inside GitHub-hosted runners on a 6-hour cron.

**State:** `workflow_state` now `disabled_manually` (verified via actions/workflows
API 2026-12-09). Cost flow has stopped.

**Remaining work:** migrate the bot to the gx10 systemd service (per REVIEW.md)
or leave disabled. No further hosted-runner minutes until then.

**Re-verify:** next usage window shows 0 hosted minutes for discord-bot.yml.
