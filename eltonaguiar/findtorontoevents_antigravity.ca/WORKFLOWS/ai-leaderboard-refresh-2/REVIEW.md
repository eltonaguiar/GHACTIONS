# REVIEW — ai-leaderboard-refresh-2

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-10 · Sheet row 11
Evidence: run_id null (never in sample) · log_line: verdict_note “residue disabled/retired/draft file (not_in_api); not a registered workflow” · side_effect: none possible — .yml.disabled duplicate of active ai-leaderboard-refresh (non-2); live -2.yml 404, mirror workflow.yml dispatch-only superseded comment.
Performance: latent only (10m timeout, fetch-depth 1, build_ai_leaderboard.py + commit via safe_push) — enabling would race active non-2. Caching: NONE (setup-python@v6 no cache). Skipped: NOT IN MIRROR (no runs). Log pull: NO — mirror-only, log/run_json null.
**Verdict: ONE_OFF_ARCHIVE / BY_DESIGN residue — keep disabled** (duplicate of active non-2; differences only checkout/setup v6 vs v7 + disabled suffix). Would change: enabled -2.yml in main, distinct name/script/output, or fresh successful -2 run.
