# badge-only batch Q — 2026-12-13T16:05Z re-verification

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: the next 8 active *scheduled* workflows alphabetically by file slug after `hindsight-learner` (batch P's last row). `hypothesis-registry-guard` was skipped — its triggers are `push`/`workflow_dispatch` only, so it can never carry a scheduled badge. Every run id below was resolved from that workflow's own `/actions/workflows/{file}.yml/runs?branch=main&event=schedule` endpoint (none borrowed), and every cited line was re-tested as a literal substring of the run's own log zip after ANSI stripping.

Workflow definitions read from main at `b249f20e2` (`git show FETCH_HEAD:<path>` in the prcheck clone).

| slug | run | attempt | created | verdict | cited line |
|---|---|---|---|---|---|
| hoffman-tracker | 49109308414 | 1 | 2026-12-13T12:25:54Z | SILENT_FAILURE | `2026-12-13T12:26:28.0199158Z Post job cleanup.` |
| honest-kill-switch | 49111860389 | 1 | 2026-12-13T12:52:12Z | GREEN_VERIFIED | `2026-12-13T12:52:53.6930888Z Pushed successfully on attempt 1` |
| hourly-master-picks | 49130097342 | 1 | 2026-12-13T15:49:30Z | GREEN_VERIFIED | `2026-12-13T15:50:06.3974243Z Consensus signals: 44` |
| hub-sync | 49126388120 | 1 | 2026-12-13T15:14:10Z | GREEN_VERIFIED (caveat) | `2026-12-13T15:14:56.9984624Z Exported 0 winning combos to hub` |
| hyro-bridge-regen | 49072215334 | 1 | 2026-12-13T05:33:31Z | GREEN_VERIFIED | `2026-12-13T05:34:48.2171946Z POST: 15 symbols, generated_at=2026-12-13T05:34:48.101844+00:00` |
| hyro-daily | 49113434602 | 1 | 2026-12-13T13:08:14Z | GREEN_VERIFIED | `2026-12-13T13:11:12.5617990Z Saved 35 result rows -> audit_dashboard/data/hyro_backtest_results.json` |
| incidents-enhancements-nightly | 49069003520 | 1 | 2026-12-13T04:55:12Z | GREEN_VERIFIED | `2026-12-13T04:56:08.7861533Z [render] totals: 196 incidents · 208 enhancements · 21 findings` |
| incubator-pipeline | 49079242271 | 1 | 2026-12-13T06:57:03Z | GREEN_VERIFIED (caveat) | `2026-12-13T07:01:10.0532044Z   Seeds: 0 | Permutations: 4987 | Backtests: 24935` |

**Result: 7 GREEN_VERIFIED (2 with caveats), 1 SILENT_FAILURE.**

## Finding 1 — hoffman-tracker: green badge, zero work, every 6 hours

Run 49109308414 took **30 s** (12:25:58 → 12:26:28) and contains exactly three run blocks: `actions/checkout@v7`, `actions/setup-python@v7`, and `pip install pymysql requests`. The next log line is `Post job cleanup.` — the fourth step, `Post Hoffman tracker report` (the whole body of the workflow: `python -m strategy_health.hoffman_tracker`), never executed. No tracker output, no DB query, no commit.

Cause: the step is gated on `if: ${{ vars.DISCORD_ENABLED == 'true' }}` (`.github/workflows/hoffman-tracker.yml` at `b249f20e2`), and `DISCORD_ENABLED` is **not a repository variable** — `GET /repos/.../actions/variables` returns 10 variables (`AI_TOURNAMENT_PIPELINE_ENABLED`, `CRYPTO_PRODUCTION_BLOCK_LONG`, `DB_*_STOCKS`, `ETF_VERIFIED_DUAL_MOMENTUM_ENABLED`, `FOREX_HARD_DISABLE`, `HF_GATE_EQUITY_BANNED_SOURCES`, `LAPTOP_SSH_PUBKEY`, `SIGN_FLIP_BASELINE`) and none is `DISCORD_ENABLED`. An undefined variable compares as `''`, so the condition is always false.

This is the documented anti-pattern: gate the *notification secret*, never the *step*. The 2026-12-10 owner directive disabled Discord delivery; the way it was done here also disabled the strategy computation, and because `contents: read` + no failure path, the badge stays green indefinitely. `schedule: 14 */6 * * *` = 4 silent no-ops per day.

Fix shape: split the step — always run `python -m strategy_health.hoffman_tracker`; pass `DISCORD_WEBHOOK_PAPER_TRADE: ${{ vars.DISCORD_ENABLED == 'true' && secrets.DISCORD_WEBHOOK_PAPER_TRADE || '' }}` so the sender short-circuits on an empty webhook, and fail the job when the tracker exits non-zero.

## Caveats recorded, not adjudicated

- **incubator-pipeline** ran real work (24,935 backtests, 20 paper-ready, 35 candidates saved, 3 files deployed to both hosts, commit `db92a8add`) but its inputs are degenerate: `[seed_extractor] WARNING: .../alpha_engine/data/alpha.db not found, returning empty` → `Seeds: 0`, and the ranked table reports `WR 100.0% MaxDD 0.0000 PF 99.00` with `Best Sharpe: 9248.51`. Those are impossible performance figures (zero drawdown, 100 % win rate, profit factor capped at 99), so the "paper-ready" labels are not trustworthy. The job is green for execution; the scoring path needs a separate defect review.
- **hub-sync** executes and pushes every hour, but exports zero combos: `Exported 0 winning combos to hub`, and `hub/data/winning_combos.json` on main is `{"winning_combos": [], "total_found": 0}` rewritten hourly. The exporter's query (`p_value < 0.05 AND win_rate > 0.55 AND total_trades >= 5`) may legitimately match nothing because `signal_recorder/data/` holds only `.gitkeep` (ephemeral DB). Treated as GREEN because the step ran and the commit landed; the empty hub panel is a data question, not a masked failure.
- **hourly-master-picks** produced 44 consensus signals from 4/10 active systems and pushed `1ed04becc`. Three remote fetches failed with `200 … unexpected mimetype: text/plain` (`claude_gainer`, `crypto_ml_edge`, `kimi`) and fell back to local files — degraded but not fatal, and exactly the same three sources were already absent from the remote set.

## Verification

8/8 run ids from each workflow's own schedule endpoint; 8/8 log zips opened as `PK`; all 7 `conclusion` values read from the API as `success` (hoffman-tracker included — that is the defect); error counts 0,0,0,0,0,0,0,0; `Traceback` counts 0 across all eight logs; all 12 cited lines re-tested as literal substrings of their own log after ANSI stripping. `vars.DISCORD_ENABLED` absence confirmed by `gh api repos/.../actions/variables` (total_count 10, no such name) and cross-checked against the workflow file at `b249f20e2`.

## Not covered by this batch

The remaining ~190 scheduled rows after `incubator-pipeline` (next cursor: `incubator-strategies`); hc-parity (RED, batch P) and hierarchical-bayes (SILENT_FAILURE, batch P, issue #2216 / PR #2217 open) left unremediated; the Auto-Shutdown HARD_STOP sources; the Polymarket 410 fetcher; the 12 open Dependabot alerts (1 critical).
