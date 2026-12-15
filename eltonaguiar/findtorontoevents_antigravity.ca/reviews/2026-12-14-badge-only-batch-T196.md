# badge-only batch T196 — 2026-12-15T00:15Z (2026-12-14 19:15 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: final slice of the `verdict_note == 'parallel review: recent runs success'` walk. Remote `data/workflows.json` at 00:07Z lists 146 rows in this class; after the T195 cursor (`walkforward-gate`) exactly 5 rows remained — the five reviewed here, closing the walk. Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint; every cited line was asserted as an exact substring of that run's ANSI-stripped log; workflow YAML and supporting files were read from main via the contents API.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **walkforward-gate** | 49420477179 | 2026-12-14T23:33:13Z | **GREEN_VERIFIED** | `2026-12-14T23:35:06.4061012Z ============================== 10 passed in 0.44s ==============================` |
| **weekly-scorecard** | 49229558110 | 2026-12-14T06:45:26Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T06:46:11.5208684Z Pushed successfully on attempt 1` |
| **weekly-strategy-scorecard** | 49047380943 | 2026-12-13T00:45:31Z | **GREEN_VERIFIED** | `2026-12-13T00:46:35.9870366Z Pushed successfully on attempt 1` |
| **weekly_score_quartile_spread** | 49314452789 | 2026-12-14T14:53:12Z | **SILENT_FAILURE** | `2026-12-14T14:54:14.2182955Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/tools/data/score_pnl_analysis.json` |
| **what-worked-insights** | 49389989039 | 2026-12-14T20:52:21Z | **GREEN_VERIFIED** | `2026-12-14T20:53:06.6034505Z Pushed successfully on attempt 1` |

## Verdict distribution

- GREEN_VERIFIED: 3 (walkforward-gate, weekly-strategy-scorecard, what-worked-insights)
- GREEN_VERIFIED_WITH_WARNINGS: 1 (weekly-scorecard — dead provenance sub-gate, issue #2338)
- SILENT_FAILURE: 1 (weekly_score_quartile_spread — no floor check, output discarded, issue #2339)

## Findings and observations

**1 — `walkforward-gate` (GREEN_VERIFIED).** PR/push/dispatch gate, no cron, 658 runs. Latest run 49420477179 (PR head 3e9515357, `fix/cpcv-pbo-timeseriescv-fallback`, 23:33Z): `tests/test_walkforward_gate.py` 10/10 PASSED in 0.44s, then the blocking PR step printed `[walkforward-gate] no changed backtest files vs origin/main — gate not applicable. PASS.` — the PR touches `alpha_engine/**` (which triggers the workflow path filter) but no backtest-result files, which is the gate's documented `--diff-base` behaviour. Read-only gate, no side effect expected.

**2 — `weekly-scorecard` (GREEN_VERIFIED_WITH_WARNINGS) → #2338.** Cron `17 6 * * 1`, 9 runs (4 schedule). Run 49229558110 (06:45Z): scorecard written (`reports/weekly_scorecard/scorecard.md`), `--strict` exited 0, artifact 2,339 B uploaded (ID 16724880415), commit c984eb90 (2 files, 2+/2−), `Pushed successfully on attempt 1`. Content is honest: 9 verdict rows = 7 NOT RUN, Provenance ledger EMPTY (0 records), Provenance resolution NO DATA. But the `--strict` provenance sub-gate has never run: every successful run (all 6: 45741965053, 45743599258, 45750637136, 46367940600, 47765395069, 49229558110) prints `- provenance gate could not run: module 'provenance_resolver' has no attribute 'gate_problems'` as a note, not an alert. `tools/weekly_scorecard.py` calls `pr.gate_problems(...)` but `tools/provenance_resolver.py` on main defines no such symbol (only `cmd_gate`, `compute_status`, `verify_resolutions`, ...), and its only two commits are both 2026-11-22. The 2026-11-22 `updates/` note claimed the extraction; the hourly `provenance-verify.yml` gate still enforces separately (latest 49424528365 success, 23:58Z).

**3 — `weekly-strategy-scorecard` (GREEN_VERIFIED).** Cron `11 0 * * 0`, 35 runs. Run 49047380943 (2026-12-13 00:45Z): `strategy_prover.py --all` wrote `tools/data/strategy_prover_results.json` and the scorecard markdown to `updates/2026-12-13-strategy-scorecard.md`; commit ced896c8 (4 files, 84+/22−), pushed on attempt 1. All 19 printed strategy rows read UNPROVEN (honest output); numpy `RuntimeWarning: Degrees of freedom <= 0` on empty slices; `drift_monitor.py --demo` stays a documented TODO and is masked with `|| true` (demo mode, not real output).

**4 — `weekly_score_quartile_spread` (SILENT_FAILURE) → #2339.** Cron `49 14 * * 1`, 11 runs. Run 49314452789 (14:53Z): `python tools/weekly_score_quartile_regression.py` only spawns `tools/analyze_audit_scores_vs_pnl.py` and returns its exit code; the analyzer has no threshold/floor logic and no non-zero exit (single `sys.exit(main())`, prints Spearman values e.g. `elite_score / recent_closed_crypto` 0.19897 — committed copy has 0.06279). So the step named **"Check spread vs floor"** checks no floor. `permissions: contents: read` and no commit step means the freshly written `tools/data/score_pnl_analysis.json` is discarded every week; the committed copy was last touched `34463f11ab` 2026-05-23. Log also shows `DB connection failed: no DB password found` (cot_lag_corrector no rows) and `BINANCE_FUTURES_DISABLED=True`.

**5 — `what-worked-insights` (GREEN_VERIFIED).** Cron `49 */4 * * *`, 1,234 runs. Run 49389989039 (20:52Z): dashboard payload fetched, analyzer processed 18 active picks (`Overall WR: 87.5% | Winners: 14 | Losers: 2`, best strategy bond 100% WR +2.7% PnL), wrote `alpha_engine/data/what_worked.json`, commit c65b8b22, pushed on attempt 1.

## Issues filed this tick

- **#2338** — [weekly-scorecard] --strict provenance gate has never run: `provenance_resolver` has no attribute `gate_problems` (all 6 successful runs since 2026-11-26). Evidence: run 49229558110 line `2026-12-14T06:46:02.3904426Z - provenance gate could not run: module 'provenance_resolver' has no attribute 'gate_problems'`; main file has no such symbol.
- **#2339** — [weekly_score_quartile_spread] green weekly while "Check spread vs floor" checks no floor and the computed JSON is discarded (committed copy stale since 2026-05-23). Evidence: run 49314452789 + main `tools/weekly_score_quartile_regression.py` / `tools/analyze_audit_scores_vs_pnl.py`.
- Both verified OPEN by read-back; duplicate searches: `gate_problems` → 0, `weekly_score_quartile` → 0, `score_pnl_analysis` → 0.

## Not done

- No PRs opened or reviewed this tick; open queue left as found at 00:07Z (PRs #2337, #2284, #2278; 28 open issues before #2338/#2339).
- `data/*.json` (generator-owned), `meta.json` and `INDEX` untouched — verdicts live in `WORKFLOWS/<slug>/reviews/` and this batch doc; no index rebuild performed.
- No workflow files edited or dispatched; no leaked-key work reopened or re-scanned; no credential value reproduced in any file.
- `_state/t196_runs.json` left untracked (scratch).
