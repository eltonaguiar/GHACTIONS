# REVIEW — bt-backtest-trades-sync-2

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-10 · Sheet row 63
Evidence: run_id null (never in sample) · log_line: meta BY_DESIGN (remapped from RETIRED token) · side_effect: none — .yml.draft snapshot superseded by active bt-backtest-trades-sync (non-2, GREEN_VERIFIED, avg 4.83m, evolved YAML cron 24 4 * * 0 / 180m / LIMIT-windowed reconnect batches vs draft's MAX(import_at) unbounded SELECT).
Performance: latent risk if enabled as-is — ~30M-row preflight MAX/COUNT, unbounded SELECT ... ORDER BY import_at BATCH=5000, 600s timeouts no reconnect, first-run ~4M-row catch-up warning in comments. Caching: NONE (setup-python@v6 no cache, pip install pymysql only). Skipped: NOT IN API (draft, GitHub does not execute). Log pull: NO — mirror-only, no run ever.
**Verdict: BY_DESIGN (dormant draft)** — canonical active successor exists; keep archived. Secret names only (values never reproduced). Would change: run/log under -2 slug, live -2.yml, or operator reactivation (then re-review cost/fragility first).
