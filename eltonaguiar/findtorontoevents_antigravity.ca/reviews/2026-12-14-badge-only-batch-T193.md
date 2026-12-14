# badge-only batch T193 — 2026-12-14T22:22Z (2026-12-14 17:22 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json`), starting at `stocks-daily` (cursor left by batch T192). Next cursor after this batch: `swarm-janitor` (21 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **stocks-daily** | 49400683391 | 2026-12-14T21:45:35Z | **GREEN_VERIFIED** | `2026-12-14T21:46:50.2562480Z ✅ Generated 30 stock picks` |
| **stocks-daily-stocksunify** | 49399165786 | 2026-12-14T21:37:49Z | **GREEN_VERIFIED** | `2026-12-14T21:39:00.6710339Z ✅ Generated 30 stock picks` |
| **stocksunify2-pull** | 49296232808 | 2026-12-14T13:22:45Z | **GREEN_VERIFIED** | `2026-12-14T13:24:21.5833099Z [stocksunify2_sync] wrote 6 picks to audit_dashboard/data/stocksunify2_active_picks.json` |
| **strategy-forward-tester** | 49389403898 | 2026-12-14T20:49:25Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T20:50:28.7814650Z [TSMOM] Total: 12 signals across 2 asset classes` |
| **strategy-health-monitor** | 49387476441 | 2026-12-14T20:39:51Z | **GREEN_VERIFIED** | `2026-12-14T20:43:15.8097203Z Found 605 strategy/source combinations with closed trades` |
| **strategy-health-report** | 49248729500 | 2026-12-14T08:54:50Z | **GREEN_VERIFIED** | `2026-12-14T08:55:27.4101460Z Tier changes (24h): 72` |
| **strategy-perf-by-class-rebuild** | 49294740261 | 2026-12-14T13:14:54Z | **GREEN_VERIFIED** | `2026-12-14T13:15:45.4649380Z   "resolved_rows": 35567,` |
| **strategy-tribunal** | 48808019190 | 2026-12-11T14:57:28Z | **SILENT_FAILURE** | `2026-12-11T14:58:03.3564432Z No tribunal changes to commit` |

## Class note — all eight rows active this batch

Every slug in T193 is `workflow_state: active` with its cron enabled; none is retired or disabled. The batch splits 7 green (5 `GREEN_VERIFIED`, 1 `GREEN_VERIFIED_WITH_WARNINGS`) and 1 `SILENT_FAILURE` (`strategy-tribunal`, issue #2328). Two adjacent pairs are near-duplicates by construction: `stocks-daily` and `stocks-daily-stocksunify` run the same generator ~8 minutes apart, and `strategy-health-monitor` / `strategy-health-report` read the same `strategy_health` state.

## Findings and observations

**1 — `stocks-daily` works, but duplicates `stocks-daily-stocksunify` (GREEN_VERIFIED).** Run 49400683391 (2026-12-14 21:45Z, cron `41 21 * * 1-5`, 151 runs) fetched 123 symbols (`✅ Fetched data for 123 stocks`; NAKD, SQ, SPLK logged `❌ All APIs failed`, all other rows came from YAHOO_FINANCE), generated 30 picks (CAN SLIM Growth 13 + Composite Rating 17, top NET 82/100 STRONG BUY), wrote `STOCKSUNIFY/scripts/data/daily-stocks.json`, `STOCKSUNIFY/data/daily-stocks.json` and `STOCKSUNIFY/public/data/daily-stocks.json`, committed `87f2e487` (2 files, 231 insertions / 235 deletions) and logged `Pushed successfully on attempt 1`. Guards OK. The three Technical Momentum screeners (24h/3d/7d) printed headers with zero picks. Because `stocks-daily-stocksunify` runs the same generator 8 minutes earlier and commits the same `STOCKSUNIFY/data/daily-stocks.json`, the later run overwrites the earlier commit with a new `pickedAt` timestamp — redundant cost, no data harm.

**2 — `stocks-daily-stocksunify` green and effectively the same job (GREEN_VERIFIED).** Run 49399165786 (2026-12-14 21:37Z, cron `32 21 * * 1-5`, 151 runs): 123 symbols, 30 picks, archived `STOCKSUNIFY/data/picks-archive/2026-12-14.json`, committed `470bf62e` (2 files, 699 insertions / 204 deletions), rebased and pushed as `143aff6a5` (`Pushed successfully on attempt 1`). Same picks as `stocks-daily` (NET 82/100 top). One of the pair should be retired by the owner; until then both burn a weekday run each.

**3 — `stocksunify2-pull` works (GREEN_VERIFIED).** Run 49296232808 (2026-12-14 13:22Z, cron `14 13 * * *`, 213 runs): `[stocksunify2_sync] wrote 6 picks to audit_dashboard/data/stocksunify2_active_picks.json`, diff 1 insertion / 1 deletion (minified single-line JSON), commit `eded1ccac5c`, `Pushed successfully on attempt 1`.

**4 — `strategy-forward-tester` green with masked warnings (GREEN_VERIFIED_WITH_WARNINGS).** Run 49389403898 (2026-12-14 20:49Z, cron `47 */2 * * *`, 2,448 runs): forex_carry `Wrote 6 carry signals`, TSMOM `Total: 12 signals across 2 asset classes` (8 futures + 4 bonds), prover scorecard evaluated and marked all 20 listed strategy/class rows `UNPROVEN`, commit `3f7aad2c`, `Pushed successfully on attempt 1`. But `connors_rsi2.py` logged `All Binance mirrors failed` for BTCUSDT/ETHUSDT/SOLUSDT/BNBUSDT and `[CRSI2] Wrote 0 picks` (SPY/QQQ had 0 signals), and every one of the four work steps is wrapped in `|| true` — a total script failure would still be green. The crypto leg of RSI-2 is dead on Binance access yet silent.

**5 — `strategy-health-monitor` writes and pushes the tier file (GREEN_VERIFIED).** Run 49387476441 (2026-12-14 20:39Z, cron `34 */4 * * *`, 1,226 runs): `Found 605 strategy/source combinations with closed trades`, tier changes applied, wrote `strategy_health/data/banned_strategies.json`, commit `1f2598dc`, `Pushed successfully on attempt 1`. Log wording caveat: the write line says `107 banned, 639 incubator` while `Summary:` says `104 banned, 635 incubator`; the file on main has arrays of 104 and 635 (the 4 `regime_*` pseudo-strategies are filtered before writing). The 2026-12-10 push-failure gate (`exit 1` after 3 failed pushes) is present in the workflow.

**6 — `strategy-health-report` computes for real now (GREEN_VERIFIED).** Run 49248729500 (2026-12-14 08:54Z, cron `52 8 * * *`, 212 runs, read-only): `Strategy Health Report -- 2026-12-14T08:55:27.150817Z`, `CORE (0)`, `INCUBATOR (639)`, `BANNED (107)`, `Tier changes (24h): 72`, then `No DISCORD_HEALTH_WEBHOOK set, skipping Discord send`. The 2026-12-13 fix that removed the never-true `vars.DISCORD_ENABLED` gate is live — the compute step runs, and the empty webhook is the intended 2026-12-10 delivery-off state.

**7 — `strategy-perf-by-class-rebuild` rebuilds and exports (GREEN_VERIFIED).** Run 49294740261 (2026-12-14 13:14Z, cron `3 13 * * *`, 198 runs): `"resolved_rows": 35567`, `"strategy_class_cells": 1036` across 11 classes (CRYPTO 899, FOREX 35, EQUITY 33, COMMODITY 18, MEMECOIN 17, UNKNOWN 10, FUTURES 9, ETF 8, BOND 4, PENNY_STOCK 2, INDEX 1); export wrote `audit_dashboard/data/strategy_perf_by_class.json` (`n_classes: 11`, `n_cells: 1036`); `Pushed d6be77382 on index-only attempt 1`.

**8 — `strategy-tribunal` computes a report every week that is never committed (SILENT_FAILURE; issue #2328).** Run 48808019190 (2026-12-11 14:57Z, cron `53 14 * * 5`, 31 runs) printed the report (`"generated_at": "2026-12-11T14:58:03Z"`, KILL rows including `volume_spike_breakout` CRYPTO n=113 WR 23.9% PF 0.48) and then logged `No tribunal changes to commit`. The Commit report step runs `git add reports/strategy_tribunal_*.json audit_trail/data/emitter_audit.json audit_dashboard/data/strategy_tribunal_latest.json 2>/dev/null || true`. `audit_trail/data/emitter_audit.json` does not exist on main, and git aborts the whole `git add` on one unmatched pathspec (exit 128, nothing staged — reproduced in a scratch repo; remove the missing path and both files stage). `2>/dev/null` hides the fatal message and `|| true` hides the exit code. Result: `reports/strategy_tribunal_*.json` has 0 files on main, and `audit_dashboard/data/strategy_tribunal_latest.json` is stale at `generated_at 2026-11-26T04:08:27Z` (last touched by the 2026-11-26 restore `a93c8006ff`). Same `No tribunal changes to commit` in 47359422876 (2026-12-04) and 46020524291 (2026-11-27). Secondary data issues in the same output: PROBATION row `vt_equity_two_day_rsi_reversal` n=73 wr=1.0 pf=0.0, and two PROBATION rows with empty `"strategy": ""`.

## Per-slug verdict summary

- **stocks-daily** (49400683391, schedule): GREEN_VERIFIED — 123 symbols / 30 picks in STOCKSUNIFY JSONs, commit 87f2e487 pushed; duplicates stocks-daily-stocksunify; 151 runs.
- **stocks-daily-stocksunify** (49399165786, schedule): GREEN_VERIFIED — same 30 picks + archive, commit 470bf62e rebased to 143aff6a5 pushed; 151 runs.
- **stocksunify2-pull** (49296232808, schedule): GREEN_VERIFIED — 6 picks written, commit eded1ccac5c pushed; 213 runs.
- **strategy-forward-tester** (49389403898, schedule): GREEN_VERIFIED_WITH_WARNINGS — carry 6 + tsmom 12 signals committed; connors RSI-2 0 picks (all Binance mirrors failed); all steps `|| true`; 2,448 runs.
- **strategy-health-monitor** (49387476441, schedule): GREEN_VERIFIED — 605 combos, banned_strategies.json written (104/635), commit 1f2598dc pushed; 1,226 runs.
- **strategy-health-report** (49248729500, schedule): GREEN_VERIFIED — report computed (CORE 0, INCUBATOR 639, BANNED 107, 72 tier changes), Discord skipped by design; 212 runs.
- **strategy-perf-by-class-rebuild** (49294740261, schedule): GREEN_VERIFIED — 35,567 rows → 1,036 cells / 11 classes exported, d6be77382 pushed; 198 runs.
- **strategy-tribunal** (48808019190, schedule): SILENT_FAILURE — issue #2328; report computed then discarded, `git add` aborts on missing `audit_trail/data/emitter_audit.json`, dashboard json stale since 2026-11-26; 31 runs.

## Issues filed this tick

- **#2328** — [strategy-tribunal] green weekly for 31 runs while its report never commits — `git add` aborts on missing audit_trail/data/emitter_audit.json, dashboard json stale since 2026-11-26.

## Not done

- No code PRs opened this tick; PR #2284 (pandas 2.1.0 → 3.1.2) and #2278 (upload-artifact 6 → 7) remain unreviewed (dependabot bumps, queued).
- PR #2325 was no longer in the open list at tick start (open PRs: #2284, #2278) — no review recorded for it here.
- `data/*.json` (generator-owned), `meta.json`, and the sheet untouched — verdicts live in the review files only.
- Did not dispatch disabled/stale workflows, did not edit any workflow file, did not commit scratch state files.
- Did not re-open or re-scan leaked-key work (#2081/#2077/#2074 stay closed). No literal credential value is reproduced in any file from this batch.
