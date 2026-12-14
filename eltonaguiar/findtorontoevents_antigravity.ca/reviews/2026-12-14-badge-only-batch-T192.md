# badge-only batch T192 — 2026-12-14T21:46Z (2026-12-14 16:46 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json`), starting at `sports-betting-refresh` (cursor left by batch T191). Next cursor after this batch: `stocks-daily` (29 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **sports-betting-refresh** | 43779773270 | 2026-11-16T00:20:21Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-11-16T00:20:27.7157314Z Error: unauthorized` |
| **sports-data-snapshots** | 43780854109 | 2026-11-16T00:31:13Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-11-16T00:31:46.4391938Z {"ok":false,"error":"unauthorized"}` |
| **sports-forensics-weekly** | 42575069885 | 2026-11-09T06:45:58Z | **GREEN_VERIFIED** | `2026-11-09T06:46:23.4041343Z ok: True segments: 31` |
| **sports-prediction-market-sync** | 43756373683 | 2026-11-15T20:08:41Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-11-15T20:09:08.3957997Z [pm-sync] HTTP error: HTTP Error 406: Not Acceptable` |
| **sports-smoke-and-e2e** | 43774227781 | 2026-11-15T23:20:00Z | **GREEN_VERIFIED** | `2026-11-15T23:21:38.0337555Z   5 passed (20.6s)` |
| **spy-data-refresh** | 49232523713 | 2026-12-14T07:07:10Z | **GREEN_VERIFIED** | `2026-12-14T07:08:45.9207578Z [fetch_spy_20d_return] yfinance OK: SPY 20d return = -6.8457%` |
| **statistical_validation** | 49188246811 | 2026-12-14T00:55:49Z | **SILENT_FAILURE** | `2026-12-14T00:58:09.9907598Z   Validated: False` |
| **stock-picks-writer** | 49299326138 | 2026-12-14T13:38:53Z | **SILENT_FAILURE** | `2026-12-14T13:39:32.9667438Z [stock_picks_writer] DRY RUN -- would insert 6 row(s), skipped 0` |

## Class note — five of eight rows are retired sports workflows

`workflow_state` is `disabled_manually` for `sports-betting-refresh`, `sports-data-snapshots`, `sports-forensics-weekly`, `sports-prediction-market-sync` and `sports-smoke-and-e2e`: all five had their cron commented out on 2026-11-28 when sports betting was scrapped (`updates/2026-11-28-empty-category-cleared-and-sports-db-scrapped.md` mentions the 17 dropped tables), with `workflow_dispatch` kept as the revival path. A switched-off workflow cannot fail, so none of the five is marked SILENT_FAILURE — their last pre-retirement runs are recorded as GREEN_VERIFIED (where the run really worked) or GREEN_VERIFIED_WITH_WARNINGS (where it was already erroring behind `|| true`). They stay in this badge class because their badge is a green run from 2026-11-09..16.

## Findings and observations

**1 — `statistical_validation` is a synthetic self-test, not a validation of trading signals (SILENT_FAILURE; issue #2326).** Run 49188246811 (2026-12-14 00:55Z, cron `23 0 * * *`) runs `python statistical_validator.py`, whose `__main__` generates `np.random.normal(0.0005, 0.02, 500)` / `np.random.normal(0, 0.02, 500)` with `np.random.seed(42)` and prints `Strategy WITH edge:` / `Sample size: 500` / `Validated: False` and the same for the random arm (Sharpe 0.516 vs 0.517, PSR 1.000). It never reads a signal file or DB row. The report step is a single-quoted heredoc (`<< 'REPORT'`), so `STATISTICAL_VALIDATION_REPORT.md` on main literally starts `# Statistical Validation Report - $(date -u '+%Y-%m-%d %H:%M UTC')` and has not changed since 2026-05-23 (commit 34463f11). The commit step then logs `fatal: pathspec 'statistical_validation.log' did not match any files` and `Nothing to push — local HEAD matches origin/main`. Same `Validated: False` + `Nothing to push` in 49048301748 and 48908798997. 210 runs.

**2 — `stock-picks-writer` never writes: the write step is gated on a repo variable that does not exist (SILENT_FAILURE; issue #2327).** Run 49299326138 (2026-12-14 13:38Z, cron `30 13 * * *`) runs the unit tests (`20 passed in 0.22s`) and the dry run: `[stock_picks_writer] candidate picks: 6`, `DRY RUN -- would insert 6 row(s), skipped 0`, `nothing written (pass --commit to write)`. The `Write to stock_picks` step is `if: (github.event_name == 'workflow_dispatch' && inputs.commit) || vars.STOCK_PICKS_WRITER_ENABLED == 'true'`, and the repo variable list (11 vars) has no `STOCK_PICKS_WRITER_ENABLED`. The workflow header says `stock_picks` is read by 11 PHP files and was frozen at ~5,047 hours; with the variable unset the backfill never happened. Same 6-candidates/nothing-written output in 49116195524 and 48980539848. 23 runs. Fix is one owner action: set the variable true, one-off dispatch with `commit=true`, or retire the workflow.

**3 — `spy-data-refresh` works: yfinance value written, committed, pushed (GREEN_VERIFIED).** Run 49232523713 (2026-12-14 07:07Z, cron `43 6 * * *`): `[fetch_spy_20d_return] yfinance OK: SPY 20d return = -6.8457%`, `Written to .../alpha_engine/data/spy_20d_return.json`, commit `065158d7` (1 file changed), `Pushed successfully on attempt 1`; hub-vintage-guard and source-reversion-guard OK. The value is identical 12-12..12-14 (weekend) but moved on market days (-3.7638 12-09, -3.3564 12-10, -7.4111 12-11), so the daily commit is a real refresh. 209 runs.

**4 — retired `sports-betting-refresh`: every endpoint Unauthorized at last runs.** 43779773270 (2026-11-16 00:20Z) logs `Error: missing THE_ODDS_API_KEY and ODDS_API_IO_KEY` once and `Error: unauthorized` 15× from `sports_picks.php?action=analyze` (10 sport passes) / `daily_picks` / `settle_picks`, each wrapped in `|| true`, so the job is green. `custom-sports-update` prints `tools/update_custom_sports_picks.py not present — skipping` and `Working tree clean. Nothing to commit.`. Same in 43761633931 and 43744858056. 882 runs. Retired 2026-11-28 — revival needs the key + endpoint auth fixed first. No issue opened.

**5 — retired `sports-data-snapshots`: trigger calls Unauthorized, masked.** 43780854109 (2026-11-16 00:31Z) ends with `=== steam-move detector ===` → `{"ok":false,"error":"unauthorized"}` and an empty body for `=== 2-leg arb scanner ===`, both plain curl pipes with no failure check; FTP prune logs `Nothing to prune (snapshot count <= 50)`. Same `unauthorized` in 43776809388 and 43775546742. 9,274 runs (was the highest-frequency sports consumer). Retired 2026-11-28. No issue opened.

**6 — retired `sports-prediction-market-sync`: Polymarket returns HTTP 406, writes 0 signals, still commits.** 43756373683 (2026-11-15 20:08Z) logs `[pm-sync] HTTP error: HTTP Error 406: Not Acceptable` then `[pm-sync] Wrote 0 signals to backfill/sports_prediction_market_signals.json` (and the alpha_engine copy), yet commits a 1-insertion/1-deletion timestamp change (commit 37199361) and logs `Pushed successfully on attempt 1`. Same 406 + 0 signals in 43722630275 and 43635873936. 354 runs. Retired 2026-11-28. No issue opened.

**7 — retired `sports-forensics-weekly`: read-only checks were healthy.** 42575069885 (2026-11-09 06:45Z, weekly Monday): `ok: True segments: 31`, `ok: True daily_rows: 13`, `validate_sports_api_schema: OK https://findtorontoevents.ca/live-monitor/api/`. Same `segments: 31` in 41401868044 and 40283988202. 23 runs. Retired 2026-11-28. No issue opened.

**8 — retired `sports-smoke-and-e2e`: 5/5 Playwright tests passed.** 43774227781 (2026-11-15 23:20Z, hourly): 5 tests on sports-betting.html passed in 20.6s (`5 passed (20.6s)`), deploy-guard job success; same `5 passed` in 43768520627 and 43762932115. Hourly cron commented out 2026-11-28; pull_request path trigger and workflow_dispatch remain. 3,702 runs. No issue opened.

## Per-slug verdict summary

- **sports-betting-refresh** (43779773270, schedule): GREEN_VERIFIED_WITH_WARNINGS — disabled_manually (retired 2026-11-28); last runs missing odds key + 15× Unauthorized masked by `|| true`; 882 runs.
- **sports-data-snapshots** (43780854109, schedule): GREEN_VERIFIED_WITH_WARNINGS — disabled_manually (retired); trigger curls `{"ok":false,"error":"unauthorized"}`, arb scanner empty; 9,274 runs.
- **sports-forensics-weekly** (42575069885, schedule): GREEN_VERIFIED — disabled_manually (retired); segments 31, daily_rows 13, schema OK; 23 runs.
- **sports-prediction-market-sync** (43756373683, schedule): GREEN_VERIFIED_WITH_WARNINGS — disabled_manually (retired); HTTP 406, 0 signals written, timestamp-only commit; 354 runs.
- **sports-smoke-and-e2e** (43774227781, schedule): GREEN_VERIFIED — disabled_manually (retired hourly cron); 5 Playwright tests passed; 3,702 runs.
- **spy-data-refresh** (49232523713, schedule): GREEN_VERIFIED — active; SPY 20d return -6.8457% written and pushed; 209 runs.
- **statistical_validation** (49188246811, schedule): SILENT_FAILURE — issue #2326; synthetic np.random fixture, both arms Validated: False, static report since 2026-05-23, nothing committed; 210 runs.
- **stock-picks-writer** (49299326138, schedule): SILENT_FAILURE — issue #2327; write step gated on unset vars.STOCK_PICKS_WRITER_ENABLED, every run a dry run (6 candidates, 0 written); 23 runs.

## Issues filed this tick

- **#2326** — [statistical_validation] green daily for 210 runs while it validates a hardcoded np.random fixture — never loads real signals, both arms Validated: False, report static since 2026-05-23.
- **#2327** — [stock-picks-writer] green daily for 23 runs while the write step never executes — STOCK_PICKS_WRITER_ENABLED unset, every run a dry run (6 candidates, 0 written).

## Not done

- No code PRs opened this tick; PR #2325 (simulation-picks-resolver USDT symbol fix, opened 21:32Z after #2322) not reviewed here — queued for next tick.
- `data/*.json` (generator-owned), `meta.json`, and the sheet untouched — verdicts live in the review files only.
- Did not dispatch the disabled or stale workflows (owner decision); did not touch retired workflow files.
- Did not re-open or re-scan leaked-key work (#2081/#2077/#2074 stay closed). No literal credential value is reproduced in any file from this batch.
- Did not commit scratch state files.
