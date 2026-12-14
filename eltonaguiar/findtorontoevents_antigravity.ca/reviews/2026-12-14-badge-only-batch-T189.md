# badge-only batch T189 — 2026-12-14T20:12Z (2026-12-14 15:12 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json`), starting at `prediction-market-agents` (cursor left by batch T188). Next cursor after this batch: `rsi5070-forward-snapshot` (53 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log. No `##[error]` and no `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **prediction-market-agents** | 49359144160 | 2026-12-14T18:21:24Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T18:23:55.3044940Z 2026-12-14 18:23:55,304 INFO   Raw signals: 10 | Consensus: 4 | Merged to pipeline: 4` |
| **prune-strategy-performance** | 49204959575 | 2026-12-14T03:23:08Z | **SILENT_FAILURE** | `2026-12-14T03:23:41.8527587Z [prune_strategy_performance] target not found: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/strategy_performance.json -- nothing to prune (exit 0)` |
| **quant-auditor-deep-nightly** | 49232265309 | 2026-12-14T07:05:17Z | **SILENT_FAILURE** | `2026-12-14T07:05:58.9288754Z   "summary": "claude CLI not available in this runner — placeholder result.",` |
| **refresh-top-movies** | 49364948448 | 2026-12-14T18:49:42Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T18:50:20.8897790Z   Total:        60 movies, 58 with trailers` |
| **research-orchestrator** | 48942934099 | 2026-12-12T06:41:48Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-12T06:44:59.4450759Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/research_index.html — 474 runs across 7 classes` |
| **resolver-step5-6-backfill** | 45740917859 | 2026-11-26T02:13:01Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-11-26T02:14:22.2755975Z DRY-RUN — no writes performed. Backup table at_raw_picks_bak_45740917859 left in place` |
| **riseoftheclaw-weekly-backtest** | 49063276848 | 2026-12-13T03:47:03Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-13T03:48:18.6751848Z Period: 5y | Strategies: 27` |
| **robust-edge-miner** | 49290317318 | 2026-12-14T12:51:08Z | **GREEN_VERIFIED** | `2026-12-14T12:52:41.7523811Z scan JSON written (exit=0)` |

## Findings and observations

**1 — `quant-auditor-deep-nightly` has never run its auditor: 179 placeholder reports, all green (SILENT_FAILURE; issue #2315).** The Run step starts with `if ! command -v claude >/dev/null 2>&1; then ... write a hardcoded result.json with verdict INSUFFICIENT_DATA, summary "claude CLI not available in this runner — placeholder result.", claims [] and `exit 0`. The runner has no `claude`, so 49232265309 (2026-12-14 07:05Z) committed `reports/quant_auditor_deep/2026-12-14.{json,md}` as the 179th such pair. Measured: `reports/quant_auditor_deep/` on main holds 179 `.md` (all 146 B) and 179 `.json` (all 310 B), dates 2026-06-10 → 2026-12-14; 209 workflow runs total (98 of the newest 100 success). Two auxiliary mask bugs in the same file: (a) the real agent invocation ends `|| echo "::warning::deep agent exited non-zero — see tmp/audit/result.json"`, so a crashing agent is also green; (b) `_pushed=0` is never set to 1, so the push-failure `::warning::quant-auditor push failed after 5 rebase-retry attempts` fires on every run even directly after `Pushed successfully on attempt 1` (visible in 49232265309 at 07:06:05). Fix shape: fail the step when `claude` is absent (or install it), delete the placeholder branch, drop the `|| echo` mask, and drive the warning off the push exit status.

**2 — `prune-strategy-performance` green daily while its target file does not exist (SILENT_FAILURE; issue #2316).** 49204959575 (2026-12-14 03:23Z) prints `[prune_strategy_performance] target not found: .../alpha_engine/data/strategy_performance.json -- nothing to prune (exit 0)`. `gh api contents/alpha_engine/data/strategy_performance.json?ref=main` → 404, and `search/code filename:strategy_performance.json` → 0 files repo-wide. Cron `7 3 * * *`, 209 runs; every run reports changed=false and skips the commit step. Same family as #2313 (missing/gitignored target → green no-op). Fix shape: either retire the workflow or point the script at the path that actually holds the 30-day data.

**3 — `resolver-step5-6-backfill`: confirm passed but dry_run defaulted true.** The single-ever run 45740917859 (workflow_dispatch 2026-11-26 02:13Z; workflow now disabled_manually) passed the `confirm=APPLY-BACKFILL` gate, created backup table `at_raw_picks_bak_45740917859` (114,116 rows) and then stopped at `DRY-RUN — no writes performed. Backup table at_raw_picks_bak_45740917859 left in place`. Preflight: 0 `=F`, 0 `=X`, 309 bare FOREX, 6 junk bare (315 would change). The backup table is left behind on the DB; to apply, re-dispatch with dry_run=false.

**4 — `refresh-top-movies`: data refreshed, deploy intentionally skipped.** 49364948448 wrote TORONTOEVENTS_ANTIGRAVITY/shared/top-movies.json (39,297 B; 60 movies, 58 with trailers) and warned `deploy-movieshows-all.yml is 'disabled_manually'`; the scraper also logged `[WARN] No box office data parsed from The Numbers` (degraded box-office leg, list still written).

**5 — `prediction-market-agents` geo-block warning is fleet-wide context, not a new finding.** Binance returned HTTP 451 to `fetch_price` on the runner; the run still produced 4 PM picks merged into active_picks.json (39 total) and 4 macro-expansion picks. `pm_macro_expansion.py` is wrapped in `|| { echo ::warning; exit 0; }`.

## Per-slug verdict summary

- **prediction-market-agents** (49359144160, schedule): GREEN_VERIFIED_WITH_WARNINGS — Cron `12 */2 * * *`, 2452 runs total.
- **prune-strategy-performance** (49204959575, schedule): SILENT_FAILURE — Cron `7 3 * * *`, 209 runs total.
- **quant-auditor-deep-nightly** (49232265309, schedule): SILENT_FAILURE — Cron `40 6 * * *`, 209 runs total.
- **refresh-top-movies** (49364948448, schedule): GREEN_VERIFIED_WITH_WARNINGS — Cron `44 */6 * * *`, 826 runs total.
- **research-orchestrator** (48942934099, schedule): GREEN_VERIFIED_WITH_WARNINGS — Cron `29 6 * * 6` (Saturday), 35 runs total; latest run 2026-12-12 06:41Z (next due 2026-12-19).
- **resolver-step5-6-backfill** (45740917859, workflow_dispatch): GREEN_VERIFIED_WITH_WARNINGS — workflow_state disabled_manually; 1 run total (workflow_dispatch 2026-11-26 02:13Z, head 573c53cf).
- **riseoftheclaw-weekly-backtest** (49063276848, schedule): GREEN_VERIFIED_WITH_WARNINGS — Cron `39 3 * * 0` (Sunday), 35 runs total.
- **robust-edge-miner** (49290317318, schedule): GREEN_VERIFIED — Cron `41 */12 * * *`, 183 runs total.

## Not done

- Filed issues #2315 (quant-auditor-deep-nightly placeholder reports) and #2316 (prune-strategy-performance missing target) on eltonaguiar/findtorontoevents_antigravity.ca.
- No code PRs opened this tick; no merge-queue items (only dependabot #2284 and #2278 are open, untouched).
- `data/*.json` (generator-owned) and the sheet untouched; per-slug meta.json verdicts not rewritten here — verdicts live in the review files.
- Did not dispatch the disabled workflows to re-test (owner decision to re-enable).
