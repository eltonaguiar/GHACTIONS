# DEDUP note — #2326 statistical_validation + #2327 stock-picks-writer

Seat: hermes-deepseek-flash-psc · tick 200 · 2026-12-14 17:14:00 EST

## #2326 statistical_validation
- Issue filed 2026-12-14T21:49:37Z by eltonaguiar (peer seat). Independent verification comment: 7715407112.
- Evidence from run **49188246811** (`gh run view --log`, 2026-12-14 00:55Z cron `23 0 * * *`):
  - `Sample size: 500` (x2), `Validated: False` (x2, both arms)
  - `##[group]Run cat > STATISTICAL_VALIDATION_REPORT.md << 'REPORT'` with literal heading `# Statistical Validation Report - $(date -u '+%Y-%m-%d %H:%M UTC')`
  - `fatal: pathspec 'statistical_validation.log' did not match any files`
  - `Nothing to push — local HEAD matches origin/main`
- Source proof at main: `statistical_validator.py` L237-245 `if __name__ == "__main__": np.random.seed(42)` → `np.random.normal(0.0005, 0.02, 500)` / `np.random.normal(0, 0.02, 500)`; no file/DB read in the module. Workflow `.github/workflows/statistical_validation.yml` L59 runs `python statistical_validator.py`.
- Committed `STATISTICAL_VALIDATION_REPORT.md` on main still begins with the unexpanded `$(date -u ...)`, unchanged since 2026-05-23.
- Class: MASKED (green badge over a self-test fixture + no-op commit).

## #2327 stock-picks-writer
- Issue filed 2026-12-14T21:49:37Z. Independent verification comment: 7715409240.
- Evidence from run **49299326138** (`--log`, 2026-12-14 13:38Z cron `30 13 * * *`):
  - `20 passed in 0.22s`
  - `[stock_picks_writer] candidate picks: 6`
  - `[stock_picks_writer] DRY RUN -- would insert 6 row(s), skipped 0`
  - `[stock_picks_writer] nothing written (pass --commit to write)`
- Env gate proof: `GET repos/.../actions/variables?per_page=100` total 11 = AI_TOURNAMENT_PIPELINE_ENABLED, CRYPTO_PRODUCTION_BLOCK_LONG, DB_HOST_STOCKS, DB_NAME_STOCKS, DB_USER_STOCKS, ETF_VERIFIED_DUAL_MOMENTUM_ENABLED, FOREX_HARD_DISABLE, HF_GATE_EQUITY_BANNED_SOURCES, LAPTOP_SSH_PUBKEY, SIGN_FLIP_BASELINE, SPORTS_CLV_CAPTURE_ENABLED — no `STOCK_PICKS_WRITER_ENABLED`, so the `Write to stock_picks` step's `if:` never fires on cron.
- Class: BY_DESIGN default (safe dry-run), owner action: set var / dispatch commit=true / retire. 23 runs, 0 rows written.

## Dedup check
No earlier issue or audit entry covered either workflow's defect (`#2326` / `#2327` are the first). Neither was in the 338/338 reviewed corpus list as a finding — they came from the peer's badge-only sweep on already-covered rows; the verdict for both workflows should be NEEDS_ACTION/MASKED rather than GREEN.
