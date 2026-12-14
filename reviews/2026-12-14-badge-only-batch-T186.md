# badge-only batch T186 — 2026-12-14T18:15Z (2026-12-14 13:15 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json` this tick; T185 recorded 153 — the generator owns that file), starting after `monthly-tournament` (cursor left by batch T185). Next cursor after this batch: `optimize-score-thresholds` (77 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log. No `##[error]` and no `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **mutation-analysis-report** | 49229140040 | 2026-12-14T06:42:19Z | **GREEN_VERIFIED** | `2026-12-14T06:42:52.6512402Z     SPREAD: 77pp  -> consider LONG-only / SHORT-only mutation` |
| **mutation-lab** | 49324457268 | 2026-12-14T15:39:17Z | **GREEN_VERIFIED** | `2026-12-14T15:44:11.1850386Z Mutations tested: 84` |
| **mutation-lifecycle-runner** | 49219152791 | 2026-12-14T05:24:26Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T05:24:59.6751724Z counts: promote=0 kill=0 stale_expire=3389 flag_artifact=0 hold=796 already_terminal=0` |
| **mysql-stale-picks-resolver** | 49213714305 | 2026-12-14T04:38:28Z | **SILENT_FAILURE** | `2026-12-14T04:40:15.1677988Z 2026-12-14T04:40:15Z [INFO] [DRY RUN] Would update 329 picks: 135 WIN, 194 LOSS` |
| **mysql_dedup_fix** | 45783239438 | 2026-11-26T08:26:57Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-11-26T08:28:01.7343138Z 2026-11-26T08:28:01Z [INFO] [DRY-RUN] Would delete 43245 duplicate rows.` |
| **news-video-healthcheck** | 49319557718 | 2026-12-14T15:16:45Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T15:17:24.8286589Z   Results: 8 OK, 9 warnings, 0 failures` |
| **non-crypto-ab-test** | 49293211613 | 2026-12-14T13:06:52Z | **SILENT_FAILURE** | `2026-12-14T13:07:46.0914713Z   Current NAV                     $10,000.00         $10,000.00` |
| **operator-review-today** | 49237187639 | 2026-12-14T07:40:18Z | **GREEN_VERIFIED** | `2026-12-14T07:42:31.6770434Z schema OK: 2 pick(s), age 0.00h, ttl 24h` |

## Finding 1 — `non-crypto-ab-test` NAV frozen at $10,000.00 for 267 snapshots (issue #2309)

`alpha_engine/data/non_crypto_ab_history.json` has 267 snapshots per arm from `2026-03-24T14:26:05Z` to `2026-12-11T19:19:58Z`, and **every one has `nav == 10000.0`** (distinct nav set `[10000.0]` for both A and B). Cause is static: `alpha_engine/non_crypto_ab_tester.py:216-227` (`compute_portfolio_value`) sets `allocation = start_capital * weight; shares = allocation / price; value = shares * price` using the same current price for both, so NAV == `start_capital * Σweight` == 10000.0 on every call; no holdings/shares are persisted in history (`{timestamp, nav, missing}` only). So `Total Return 0.0%`, `Sharpe 0.0`, `Win Rate 0.0%`, `Max Drawdown 0.0%`, and `Leader: A (Conservative) (+$0.00)` (the `nav_a >= nav_b` tie-break) print on every run while the badge stays green. Even the in-session run 48856919584 (2026-12-11T19:19:20Z, fetched 22/22 symbols) logged NAV 10000.0.

Second defect in the same workflow: 3 of 4 crons are off-hours. `_is_market_hours` (:74-96) requires 09:30-16:00 America/New_York, so the 2026-12-14 runs at 01:28Z, 07:33Z and 13:07Z all printed `Market closed ... Use --force to override`; the `1 13 * * 1-5` cron is commented `09:30 ET (13:30 UTC)` but 13:01 UTC is 08:01 EST / 09:01 EDT. A market-closed run still prints the comparison, rewrites `non_crypto_ab_report.json` (`[main 823bce04] ... 1 file changed, 1 insertion(+), 1 deletion(-)` — generated_at only) and pushes it, so the commit stream looks alive while nothing is measured.

## Finding 2 — `mysql-stale-picks-resolver` daily cron is permanently dry-run (issue #2310)

Run 49213714305 (2026-12-14T04:38:28Z, schedule) logs `Mode: dry_run=true | max_age_days=30 | batch_size=500` and `[DRY RUN] Would update 329 picks: 135 WIN, 194 LOSS`; identical on 49067319100 (12-13) and 48931498475 (12-12). `.github/workflows/mysql-stale-picks-resolver.yml:63` is `DRY_RUN="${{ github.event.inputs.dry_run || 'true' }}"`, and `github.event.inputs` is empty on `schedule` → `'true'` → `--dry-run`; the daily `25 4 * * *` cron can therefore never apply. The only 2 `workflow_dispatch` runs (both 2026-11-26: 45743061000 dry_run=true with 413 picks; 45750247356 cancelled) did not apply either. Resolution summary: queried 419, skipped_no_price 90, win 135, loss 194, errors 0.

## Per-row notes

- **mutation-analysis-report** (49229140040, schedule): GREEN_VERIFIED — weekly cron `13 6 * * 1`; real output (`SPREAD: 77pp -> consider LONG-only / SHORT-only mutation`, WORST-symbol lines) and 3,703 B / 4-file artifact uploaded. Cache restore missed (no `compat_matrix_prev`), so `matrix_diff` wrote the 'No previous matrix' placeholder — cold-cache first run only.
- **mutation-lab** (49324457268, schedule): GREEN_VERIFIED — cron `31 */3`; scout + 9 mutate jobs + promote all success (11 jobs). `Mutations tested: 84`, `Passed gates: 3`, `Live picks: 13`, commit `e9b45df` (+142/-112), pushed attempt 1.
- **mutation-lifecycle-runner** (49219152791, schedule): GREEN_VERIFIED_WITH_WARNINGS — scheduled step is dry-run by design (workflow L53-57); apply arm (L59-64) needs workflow_dispatch `apply=true` **and** repo variable `MUTATION_LIFECYCLE_ENABLED=1`, which is not among the repo variables returned (9 vars, none named that). `applied: False`, `counts: promote=0 kill=0 stale_expire=3389 flag_artifact=0 hold=796 already_terminal=0`. Owner-gated staged rollout.
- **mysql-stale-picks-resolver** (49213714305, schedule): SILENT_FAILURE — Finding 2, issue #2310.
- **mysql_dedup_fix** (45783239438, schedule): GREEN_VERIFIED_WITH_WARNINGS — workflow_dispatch-only, last run 45783239438 on 2026-11-26T08:26:57Z (18 days ago), dry-run (`dry_run` default 'true'). Reported `Duplicates: 43245 extra rows found across 11059 groups.`, BEFORE=AFTER=153,217 rows, `Duplicate rows removed: 0`; `Index 'uq_trading_picks_dedup' already exists — skipping CREATE.` so a unique index coexists with 43,245 reported duplicate rows (index/predicate mismatch worth owner review). Nothing applied; manual owner action needed.
- **news-video-healthcheck** (49319557718, schedule): GREEN_VERIFIED_WITH_WARNINGS — cron `3 15 * * 1,4`; `Results: 8 OK, 9 warnings, 0 failures`; the 9 warnings are HTTP 404 on Sky News, Al Jazeera, France 24, DW, NHK, Euronews, TRT, WION, India Today. Identical 8 OK / 9 warnings on 2026-12-10 run 48577947348; script exits 0 on warnings so 9/17 channels stay broken. Warning only, not filed.
- **non-crypto-ab-test** (49293211613, schedule): SILENT_FAILURE — Finding 1, issue #2309.
- **operator-review-today** (49237187639, schedule): GREEN_VERIFIED — cron `19 7 * * *` (header echoes `30 7 * * *`, cosmetic mismatch); `seed OK: 2 pick(s)`; wrote 6,120 B `operator_review_today.json` (picks=2); `schema OK: 2 pick(s), age 0.00h, ttl 24h`; pushed attempt 1.

## Issues filed this tick

- **#2309** `[non-crypto-ab-test]` NAV frozen at $10,000.00 for 267 snapshots; compute_portfolio_value prices shares at the same spot it values them; 3 of 4 crons off-hours and still commit the report.
- **#2310** `[mysql-stale-picks-resolver]` daily 04:25 UTC cron permanently dry-run (`github.event.inputs.dry_run || 'true'` = 'true' on schedule); 329 picks never resolved.

Row verdicts in `data/workflows.json` are generator-owned and were not edited. `data/*.json` untouched. Also verified this tick: #2307/#2308 merged 17:51:55Z/17:52:00Z — fix text present on main (`ml-gatekeeper-train-ab.yml` L120 `matrix.arm.drop == 'true' && '1' || '0'`; `audit_dashboard/check_top_picks_outcome.py` L21 `import importlib.util, types`); Deploy Rise of the Claw run 49353567108 success with `restored portfolio state: 2856814B`, `Found 1 artifact(s)`, HTTP 200 on all four assets (12/12 recent runs success) — the old 48573585478 defect is fixed on main.

## Not done

- No PR for #2309/#2310 (fixes are small and specified in the issues).
- No merges/reviews of PRs #2284 / #2278; no issue comments on other open issues; sheet/tracker not edited.
- Validation pending: #2307 (ml-gatekeeper 19:41Z), #2308 (momentum-scanner 20:41Z).
