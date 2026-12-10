# REVIEW — clear-channel-command

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only + targeted log pull) · Date: 2026-12-10 · Sheet row 74
Evidence: run_id 48174926668 (success 2026-12-08T22:19:09Z main, latest); failed run 48072975550 log-pulled (quota 3854 at pull): `ERROR:__main__:Bot lacks permission to delete messages in channel … grant MANAGE_MESSAGES` / `Error: nothing was deleted - the bot most likely lacks MANAGE_MESSAGES in this channel` / `##[error]Process completed with exit code 1.` · side_effect: manual Discord channel clear via signal_aggregator/clear_channel_command.py (dispatch inputs channel/limit/dry_run).
Performance: cost 6 runs avg 1.0m failure 50% wasted 3.0; measured 4 runs 2 failures avg 0.73. Pattern: latest 5 all dispatch — failures pre-2026-12-08 deliberate honest-red on Discord 403; post-fix 3/3 green-with-warning (preflight skips deletion, `::warning title=OWNER_ACTION_REQUIRED`); only broken probe fails now. Caching: NONE (setup-python@v7 no cache, uncached pip requests). Skipped: none in latest 5 (conditional steps by design). Log pull: YES (above, quota-guarded).
Trigger correction: workflow_dispatch only (sheet pull_request/ACTIVE_WORK stale); mirror workflow_state disabled_manually.
**Verdict: NEEDS-OWNER** — retain, negligible cost; sole blocker is external Discord grant of Manage Messages on #freshpicks. Would change: owner grants → re-dispatch dry_run first → KEEP/enabled; grant refused → DISABLE-CANDIDATE.
Suggested sheet VerdictNote: `NEEDS-OWNER: grant MANAGE_MESSAGES on #freshpicks; post-Dec08 runs green-warning.`
