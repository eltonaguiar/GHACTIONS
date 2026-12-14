# badge-only batch T187 — 2026-12-14T18:54Z (2026-12-14 13:54 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json` this tick), starting at `optimize-score-thresholds` (cursor left by batch T186). Next cursor after this batch: `pick-funnel-nightly` (69 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log. No `##[error]` and no `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **optimize-score-thresholds** | 49204800863 | 2026-12-14T03:21:48Z | **GREEN_VERIFIED** | `2026-12-14T03:22:22.7025299Z Dashboard data found: 3500 closed picks` |
| **overnight-mutations** | 48922187597 | 2026-12-12T02:56:39Z | **SILENT_FAILURE** | `2026-12-12T02:59:35.0526644Z 02:59:35 [INFO] Data fetched: 0 symbols ready` |
| **parquet-ingest** | 49337808154 | 2026-12-14T16:40:28Z | **SILENT_FAILURE** | `2026-12-14T16:41:51.2577621Z 2026-12-14 16:41:51,257 INFO Ingestion complete: 15000 new bars across 15 pairs x 2 intervals` |
| **pead-shadow-collector** | 48887676433 | 2026-12-11T22:18:12Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-11T22:36:32.4997881Z [pead_shadow_runner] 2026-12-11T22:36:32.499520+00:00 — 0 PEAD shadow signal(s)` |
| **penny-skyrocket-runner** | 49312177139 | 2026-12-14T14:42:23Z | **GREEN_VERIFIED** | `2026-12-14T14:43:31.4705442Z 2026-12-14 14:43:31,470 [INFO] skyrocket_detector: Scan complete: 0 picks from 43 symbols` |
| **php52-compat-lint** | 49297939865 | 2026-12-14T13:31:39Z | **GREEN_VERIFIED** | `2026-12-14T13:32:19.1559204Z php52 lint: 137 file(s) scanned, 0 new finding(s), 0 baselined` |
| **php52-gate** | 48164923894 | 2026-12-08T21:24:58Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-08T21:28:27.5321827Z PHP 5.2 validation passed: 7 file(s)` |
| **pick-flow-snapshot-fast** | 45783312535 | 2026-11-26T08:27:29Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-11-26T08:30:35.2864610Z pick_flow_snapshot: 2026-11-19 .. 2026-11-26` |

## Finding 1 — `overnight-mutations` evolves on zero symbols (issue #2312)

Run 48922187597 (2026-12-12T02:56:39Z, weekly schedule) logs Binance `HTTP Error 451` on all 5 mirrors for all 6 symbols (90 mirror failures), CoinGecko fallback failures (15×; only BTCUSDT/SOLUSDT/AVAXUSDT at the 100-candle tier returned 42 candles), `Data fetched: 0 symbols ready`, then 500 generations × 800 genomes with `Best=0.0000 GenBest=0.0000 T1surv=0 T2pass=0`, `TIER 3 results: 0/200 passed`, and commits `[main 2a161e1f] Overnight mutation results 2026-12-12 [skip ci]`. Identical `Data fetched: 0 symbols ready` on 48491829468 (12-10), 47470436966 (12-05), 46100487115 (11-28), 43544555067 (11-14), 41158560307 (10-31).

Static cause: `alpha_engine/run_massive_mutations.py:999-1002` aborts only when `btc_100` is empty; the 42-candle CoinGecko response for the 100 tier satisfies that guard while `data_2000` is empty for every symbol (`:991-997`), so all 400,000 evaluations score 0.0 and `massive_mutation_results.json` (`top_genomes: []`, `final_survivors: 0`) is committed by `.github/workflows/overnight-mutations.yml:56-64`.

## Finding 2 — `parquet-ingest` ingests 15,000 bars and discards all of them (issue #2313)

Run 49337808154 (2026-12-14T16:40:28Z) logs `Ingestion complete: 15000 new bars across 15 pairs x 2 intervals`, then `The following paths are ignored by one of your .gitignore files:` / `data/parquet` / `Nothing to push — local HEAD matches origin/main`. `.gitignore` contains both `*.parquet` and `data/parquet/`; `git ls-tree FETCH_HEAD data/parquet` has 0 tracked files; the workflow has no artifact upload and nothing in the repo reads `data/parquet`. 1,236 runs total, 6/day, all green; same on 49289849577 (12:48Z).

## Per-row notes

- **optimize-score-thresholds** (49204800863, schedule): GREEN_VERIFIED — daily `3 3 * * *`; fetched production dashboard_data.json, `Dashboard data found: 3500 closed picks`, `Loaded 3500 closed picks`, wrote `data/score_thresholds.json` (ALL threshold=70 PF=9.26 n=20; BOND/FUTURES n=0), commit `f7ce5537`. Header comment says 03:30 UTC vs cron 03:03 — cosmetic.
- **overnight-mutations** (48922187597, schedule): SILENT_FAILURE — Finding 1, issue #2312.
- **parquet-ingest** (49337808154, schedule): SILENT_FAILURE — Finding 2, issue #2313.
- **pead-shadow-collector** (48887676433, schedule): GREEN_VERIFIED_WITH_WARNINGS — weekday `11 22 * * 1-5`; earnings calendar `{"ok": true, "ticker_count": 498, "completed": 498, "missing": 0}`, `0 PEAD shadow signal(s)`, `no new signals; log unchanged`; commit `16d74a96` (earnings cache), `Pushed successfully on attempt 1`. `pead_shadow_log.jsonl` has 5 entries ending 2026-11-20T22:21:09Z → 16-weekday 0-signal streak; signal needs surprise>=5% and days_since<=3 (`equity_pead_strategy.py:37-39,193`), plausible post-Q3 lull, recheck after January earnings.
- **penny-skyrocket-runner** (49312177139, schedule): GREEN_VERIFIED — weekday `34 14 * * 1-5`; `Scanning 69 symbols`, `Fetched data for 43 / 59 symbols`, `Scan complete: 0 picks from 43 symbols`, `Saved 0 picks`, commit `f48321a2`. 0 picks for 7 sessions since 2026-12-03 (1 pick); 11-26 had 2 picks → detector is alive, score gate just selects nothing.
- **php52-compat-lint** (49297939865, push): GREEN_VERIFIED — `php52 lint: 137 file(s) scanned, 0 new finding(s), 0 baselined` (5 stubbed files skipped), `18 passed in 1.27s`.
- **php52-gate** (48164923894, pull_request): GREEN_VERIFIED_WITH_WARNINGS — last real gate run 2026-12-08 (PR #1601): `PHP 5.2 validation passed: 7 file(s)`, `7 passed in 0.44s`. Two later 2026-12-09 push runs (48284369843, 48265920324) are failures on non-main branches named after the workflow path with 0 jobs and 404 logs (workflow never started) — not gate failures. Push path filter covers only investments/**/*.php + tools/validate_php52.py; last commit touching investments/** is a93c8006 (2026-11-26). Row's `last_completed_run` 45917775056 is stale.
- **pick-flow-snapshot-fast** (45783312535, workflow_dispatch): GREEN_VERIFIED_WITH_WARNINGS — last dispatch 2026-11-26 (18 days ago); wrote `reports/pick_flow_snapshot.json` (2026-11-19..2026-11-26), commit `5f4e89a0`. Report now regenerated by audit-dashboard.yml (:954; `_meta.generated_at` 2026-12-14T17:12:23Z); disabled duplicate `.github/workflows/disabled/pick-flow-snapshot-fast.yml.disabled` exists → retirement candidate.

## Issues filed this tick

- **#2312** `[overnight-mutations]` green 500 generations / 400,000 evals on 0 loaded symbols (Binance 451; btc_100 guard lets data_2000={} proceed; commits final_survivors=0).
- **#2313** `[parquet-ingest]` green every 4h / 1,236 runs while 15,000 ingested bars per run are gitignored and discarded.

Row verdicts in `data/workflows.json` are generator-owned and were not edited. `data/*.json` untouched. Also noted: #2311 opened by another seat (fix for #2310) during this tick; open issues 20 (incl. PRs #2284/#2278); no open PRs other than the two dependabot ones.

## Not done

- No PRs for #2312/#2313 (fixes specified in the issues).
- No review/merge decision on #2284 / #2278; no comments on other open issues; sheet/tracker not edited.
- Validation pending: #2307 19:41Z, #2308/#2306 20:41Z, #2311/#2310 after next 04:25Z cron.
