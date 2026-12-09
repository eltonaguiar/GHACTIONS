# REVIEW — discord-bot (mausbot-eltonsdesktop, reviewer)

## Verdict: BY_DESIGN (confirmed — cost-flagged, high-volume bot with optimization opportunities)
Corpus meta verdict BY_DESIGN with cost flag (343.6 min/run over 33 runs = 11338 min, 0% fail).
Fresh check confirms this is a high-volume Discord bot workflow.

## Evidence (run_id + log_line)
Run 48058483743 (2026-12-07T17:58Z, success, 5h40m):
- Step "Install dependencies": pip install discord.py requests numpy pandas pymysql (11s)
- Step "Pull latest data before starting": git pull with 75s timeout
- Step "Run Discord bot": `timeout 20400 python discord_bot.py` ran 5h40m, exited rc=124 (timeout)
- Self-restart dispatch attempted (failed, safety cron fallback)

Run conclusion = success.

## Assessment
BY_DESIGN confirmed — the bot runs continuously by design (5h50m sessions, self-restarting every ~6h to stay under GitHub's 6h job limit). 33 runs over the window = ~4x/day, consistent with 6h cycle.

## Optimization opportunities (actionable):
1. **Pip cache key missing dependency path**: The step `pip install discord.py requests numpy pandas pymysql` uses `cache: 'pip'` but no `cache-dependency-path`. Adding `cache-dependency-path: requirements.txt` (or a dedicated deps file) would make the cache restorable and avoid 11s reinstall on cache miss. Current run shows ~11s pip install.

2. **Git pull overhead**: `git pull origin main` runs every restart (~4x/day). The workflow checks out with `fetch-depth: 1` but doesn't cache the repo. Could use `actions/cache` for the repo root to skip the full git pull on restart, saving ~5-10s per cycle.

3. **Self-restart dispatch failure**: The self-restart dispatch failed in this run (`gh workflow run` failed, fallback to safety cron). The restart logic should be hardened — ensure `gh workflow run` has proper token scopes, or use the `cancel-in-progress: false` + safety cron pattern correctly.

4. **Runner reuse consideration**: Since the bot runs continuously with self-restart, GitHub's 6h job limit forces the 5h50m cycle. No action runner change possible, but the restart dance could be simplified by using a scheduled workflow trigger instead of self-dispatch.

Recommendation: Add `cache-dependency-path: requirements.txt` (or create one) to the pip step; harden the self-restart dispatch; evaluate if the 6h cycle can use a scheduled trigger instead of self-dispatch for reliability.

## Evidence (run_id + log_line)
Run 48058483743 (2026-12-07T17:58Z, success, 5h40m):
- Step "Install dependencies": 11s pip install (cache miss/hit unclear)
- Step "Run Discord bot": 5h40m (17:58:53 to 23:38:53), exited rc=124 (timeout)
- Self-restart dispatch failed: `gh workflow run` failed, fell back to safety cron

Run conclusion = success.
