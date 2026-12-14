# badge-only batch T190 — 2026-12-14T20:40Z (2026-12-14 15:40 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json`), starting at `rsi5070-forward-snapshot` (cursor left by batch T189). Next cursor after this batch: `self_optimizing_trading` (45 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log. No `##[error]` and no `Traceback` in the cited green logs (the only Traceback seen, sec-edgar-fetch Sunday run 49076487498, is recorded as a masked failure).

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **rsi5070-forward-snapshot** | 49238867299 | 2026-12-14T07:51:53Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T07:55:59.3303442Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/entry_conditions_forward.json (3852 stamped / 4000 cohort)` |
| **runner-smoke-test** | 48180267447 | 2026-12-08T22:48:23Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-08T22:49:32.0742734Z runner.name        = gx10-arm64-linux-2` |
| **runner-smoke-test-linux** | 45907858271 | 2026-11-26T22:56:06Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-11-26T22:56:09.6918505Z Linux gx10-c9b9 7.0.0-1025-nvidia #26~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Tue Nov  3 19:27:25 UTC 2 aarch64 aarch64 aarch64 GNU/Linux` |
| **schema-drift-audit** | 49207991095 | 2026-12-14T03:49:37Z | **SILENT_FAILURE** | `2026-12-14T03:50:19.8301810Z WARNING: Baseline is empty (run --snapshot first). Nothing to compare.` |
| **schema-drift-watchdog** | 49259233920 | 2026-12-14T09:54:45Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T09:55:19.5965704Z Added: 18 | Removed: 0 | Type-changed: 0` |
| **scrape-events** | 49216850618 | 2026-12-14T05:05:45Z | **SILENT_FAILURE** | `2026-12-14T05:10:14.4860753Z   "error": "Database connection failed: Access denied for user 'ejaguiar1_events'@'localhost' (using password: YES)"` |
| **sec-edgar-fetch** | 49295589777 | 2026-12-14T13:19:20Z | **SILENT_FAILURE** | `2026-12-14T13:19:34.4886410Z   Tickers processed: 0` |
| **secret-rotation-check** | 49235906469 | 2026-12-14T07:31:13Z | **GREEN_VERIFIED** | `2026-12-14T07:31:20.1024234Z | `GH_PAT` | eltonaguiar | 2027-01-04 | 21 | **ok** |` |

## Findings and observations

**1 — `schema-drift-audit` has never compared a schema: baseline is an empty placeholder, green for 211 runs (SILENT_FAILURE; issue #2317).** Run 49207991095 (2026-12-14 03:49Z) runs `python tools/db_schema_snapshot.py --check`, which prints `WARNING: Baseline is empty (run --snapshot first). Nothing to compare.` On main `tools/data/schema_baseline.json` is `{"generated_at": null, "db": "ejaguiar1_stocks", "tables": {}, "note": "Run python tools/db_schema_snapshot.py --snapshot to populate"}`, unchanged since the 2026-05-23 stripped-history reset (commit 34463f11). `cmd_diff()` returns 0 on an empty baseline *before* calling `fetch_schema()`, so the workflow has never contacted MySQL (the step's `DB_HOST:` and `DB_USER:` env lines are also blank — both secrets unset; only `DB_PASS_STOCKS` is present). 211 runs total; last 30 = 27 success / 3 failure. A real breaking drift (column removed or retyped) cannot fail it. Its working twin, `schema-drift-watchdog`, does the real comparison.

**2 — `sec-edgar-fetch` green daily while Form 4 fetch does zero work (SILENT_FAILURE; issue #2318).** Run 49295589777 (2026-12-14 13:19Z) printed `Tickers processed: 0` / `Filings parsed: 0` / `Trades inserted: 0` for Batch 1 and `Tickers: 0, Trades: 0` for Batches 2 and 3. The endpoint answers `ok=true` (so the `else: print(Error)` does not fire) and the rest of the API is alive (`Cluster alerts: 1`, `CLF: 3 insiders bought $2,316,501`, `Quarter: Q3-2026  Multi-fund overlap stocks: 0` with the designed `::warning`). Checked 4 of 4 runs back to the 2026-12-10 `SM_ADMIN_KEY` refactor: 48554839187, 48790561204, 49076487498, 49295589777 — all 0/0/0. Additionally the Sunday 13F leg is masked: 49076487498 (2026-12-13 06:24Z) throws `json.decoder.JSONDecodeError: Expecting value: line 2 column 1 (char 1)`, prints a bare `13F: `, and stays green because the step ends in `|| echo "13F: $RESULT"`. 182 runs total.

**3 — `scrape-events` scrapes fine but its DB sync has been rejected 1045 for 5/5 daily runs and still says "Database sync triggered successfully" (SILENT_FAILURE; issue #2319).** Run 49216850618 (2026-12-14 05:05Z) scraped 5,330 unique events, saved 16,153 to events.json, committed 492ff43d and pushed. The sync leg then failed on chunk 1: `Access denied for user 'ejaguiar1_events'@'localhost' (using password: YES)`; the duplicate finder returned the same error; `Database stats` reported all zeros with the same error. The step prints `Database sync triggered successfully` regardless and the run concludes success. Daily runs 48476811324 (12-10), 48717984335 (12-11), 48934211344 (12-12), 49069779782 (12-13), 49216850618 (12-14) all contain the same denial. This is the server-side PHP host's own `@'localhost'` credential, distinct from #2214's mirror import user, same rotation window. The 03:59Z schedule is a seasonal gate (`Skipping inactive seasonal cron: cron '58 3 * * *'`) that skips unless local time is 23:58. Cosmetic: the push loop prints `Pushed successfully on attempt 1` and `Push attempt 1 failed, retrying...` in the same second (2026-12-14T05:10:29.4154531Z / .4157918Z).

**4 — `schema-drift-watchdog` is the real check and passes with accumulated warnings.** 49259233920 (2026-12-14 09:54Z) connected as `ejaguiar1_stocks` using `DB_STOCKS_PASSWORD` and diffed against `schemas/baseline_2026-05-31.json`: `Added: 18 | Removed: 0 | Type-changed: 0`, 18 `##[warning]SCHEMA_DRIFT_ADDED ...` lines, terminal `OK: no breaking schema drift`. Only added columns warn by design; removed/retyped columns would `::error::` and exit 1. The baseline is 6.5 months old — 18 additions are permanently tolerated warnings; refreshing it is a cheap follow-up.

**5 — `runner-smoke-test` badge is stale: newest two runs are push-triggered failures with zero jobs.** The row's last success 48180267447 (2026-12-08 22:48Z) is a genuine probe on self-hosted `gx10-arm64-linux-2` (`workflow files: 420`, `tracked files: 53042`, `repo size: 2.1G`, deliberate warning surfaced, `smoke test finished on gx10-arm64-linux-2 (Linux)`). But the two newest runs — 48284589217 (2026-12-09T10:46:32Z) and 48266381104 (2026-12-09T09:00:49Z) — conclude `failure` with **0 jobs** (`total_count: 0`) and no logs (404). Both were `push` events from branch `fix/forward-trackers-20261209` (since deleted), whose copy of `runner-smoke-test.yml` contained unresolved conflict markers around `actions/checkout@v7` (`<<<<<<< HEAD`), so GitHub made a parse-failure run with no jobs. Main's copy is clean and workflow_dispatch-only.

**6 — `runner-smoke-test-linux` probe is real; 18 days stale.** 45907858271 (2026-11-26 22:56Z) is a workflow_dispatch probe on `gx10-arm64-linux-3`: ARM64, 20 cpus, 121Gi RAM, egress 200/200, python 3.12.3, all checked packages OK except `lightgbm MISSING (ModuleNotFoundError)`, `passwordless sudo: NO`, root disk 81% (697G/916G). Workflow has 0 crons and 8 runs; nothing has dispatched it since 2026-11-26.

**7 — `rsi5070-forward-snapshot` recomputed cleanly; push needed 3 attempts.** 49238867299 (2026-12-14 07:51Z) stamped 3,852 of the 4,000-event cohort and wrote entry_conditions_forward.json; n=458/150, verdict stays `CONDITIONAL TRACKING EXCEPTION — forward-shadow only, NEVER sized` (net PF 1.069, CI-LB 0.8791). Two `error: failed to push some refs` lines at 07:56:00 and 07:56:03, then `Pushed successfully on attempt 3` at 07:56:06. 181 runs total.

**8 — `secret-rotation-check` works as designed.** 49235906469 (2026-12-14 07:31Z): table shows `| `GH_PAT` | eltonaguiar | 2027-01-04 | 21 | **ok** |`, `- today: `2026-12-14``, verdict `all credentials inside their declared expiry`; 511 B artifact uploaded. 7 runs, cron `13 7 * * *`. Caveat: the registry covers only GH_PAT, not the 10 rotated DB passwords.

## Per-slug verdict summary

- **rsi5070-forward-snapshot** (49238867299, schedule): GREEN_VERIFIED_WITH_WARNINGS — 1 cron, 181 runs total.
- **runner-smoke-test** (48180267447, workflow_dispatch): GREEN_VERIFIED_WITH_WARNINGS — 0 crons, 33 runs total; newest 2 push runs failed with 0 jobs from a conflict-marker branch copy.
- **runner-smoke-test-linux** (45907858271, workflow_dispatch): GREEN_VERIFIED_WITH_WARNINGS — 0 crons, 8 runs total; last run 2026-11-26.
- **schema-drift-audit** (49207991095, schedule): SILENT_FAILURE — cron `40 3 * * *`, 211 runs total; issue #2317.
- **schema-drift-watchdog** (49259233920, schedule): GREEN_VERIFIED_WITH_WARNINGS — cron `50 9 * * *`, 220 runs total.
- **scrape-events** (49216850618, schedule): SILENT_FAILURE — 2 crons, 255 runs total; issue #2319.
- **sec-edgar-fetch** (49295589777, schedule): SILENT_FAILURE — 2 crons, 182 runs total; issue #2318.
- **secret-rotation-check** (49235906469, schedule): GREEN_VERIFIED — cron `13 7 * * *`, 7 runs total.

## Issues filed this tick

- **#2317** — [schema-drift-audit] green nightly for 211 runs while its baseline is an empty placeholder — the check never compares anything.
- **#2318** — [sec-edgar-fetch] green daily for 182 runs while Form 4 fetch processes 0 tickers / 0 filings / 0 trades.
- **#2319** — [scrape-events] green daily while DB sync is rejected (1045 ejaguiar1_events) and the log still says 'Database sync triggered successfully'.

## Not done

- No code PRs opened this tick; no merge-queue items (open PRs remain dependabot #2284 pandas and #2278 upload-artifact, untouched).
- `data/*.json` (generator-owned), `meta.json`, and the sheet untouched — verdicts live in the review files.
- Did not dispatch the disabled or stale workflows (owner decision); did not touch the deleted branch's history.
- Did not re-open or re-scan leaked-key work (#2081/#2077/#2074 stay closed). #1917 is closed (verified via API).
