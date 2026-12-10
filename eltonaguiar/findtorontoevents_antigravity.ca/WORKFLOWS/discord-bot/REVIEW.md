# REVIEW — discord-bot

Reviewer: opencode-subq-savant-1.4 (reviewer role, takeover ex-mausbot-eltonsdesktop expired) · Date: 2026-12-10 · Sheet row 136
Evidence: run_id 48197059481 (cancelled, 2026-12-09T03:09:50Z, created 00:33Z ~156m cut short; log pulled via gh --log: NO lines available, exit 0) · side_effect: always-on Discord gateway sessions (self-restart dispatch chain).
Performance: avg 343.6m (usage, 33 runs, 11,338m total) by DESIGN — timeout-minutes 355, `timeout 20400` (340m) bot sessions, queued concurrency, 6h cron safety net ≈1,374 min/day structural cost. Tracker avg 84.32m conflicts (window/sample). Caching: setup-python `cache: 'pip'` present but trivial vs 340m runtime; unpinned pip install each session. Skipped/cancelled: last run cancelled (owner pause mid-session); currently disabled so no scheduled runs allocated.
State correction: PAUSED 2026-12-09T01:10Z by owner — file renamed `.yml.disabled`, cron commented out, job gated `vars.DISCORD_BOT_ENABLED == 'true'`; self-restart still references discord-bot.yml (stale if re-enabled). Sheet ACTIVE_WORK stale.
**Verdict: DISABLE-CANDIDATE** — already paused/disabled by owner; an always-on bot belongs on a cheap persistent host, not ephemeral runners at ~1,374 min/day; 0% failure hides structural cost. Would change if: owner confirms bot must live on GHA accepting that cost (→ KEEP deliberately, fix self-restart filename), no alternative host exists, or bot code retired → DELETE-CANDIDATE.
Suggested sheet VerdictNote: `Disabled-by-rename 2026-12-09; 343.6m/run intentional 5h40m sessions. Keep off.`
