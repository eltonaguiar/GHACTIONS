# badge-only batch T185 — 2026-12-14T17:09Z (2026-12-14 12:09 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 153
rows in `data/workflows.json`), starting at `ml-gatekeeper-train-ab` (cursor left by batch T184). Next cursor
after this batch: `monthly-tournament`.

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none
borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.
No `##[error]` or `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **ml-gatekeeper-train-ab** | 49154937286 | 2026-12-13T19:42:45Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-13T19:45:43.4263422Z   Hold-out AUC:        0.655` |
| **ml-health-monitor** | 49284421475 | 2026-12-14T12:18:08Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T12:18:43.2835561Z Summary: 2/8 systems healthy` |
| **ml-model-autotraining** | 49290041035 | 2026-12-14T12:49:37Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T12:53:57.3247344Z Total resolved: 23` |
| **ml-staleness-watchdog** | 49299977219 | 2026-12-14T13:42:18Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T13:42:59.2954791Z Summary: 10 fresh, 0 stale, 2 missing, 0 skipped` |
| **ml-strategy-reviver** | 49332589365 | 2026-12-14T16:16:35Z | **GREEN_VERIFIED** | `2026-12-14T16:18:02.4815228Z Merged 8 reviver picks into active_picks.json (owner=ml_strategy_reviver, duplicates=0, foreign preserved=26, total=34)` |
| **model-picks-emission** | 49192707916 | 2026-12-14T01:35:26Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T01:48:29.5295119Z WARNING: price series empty after cleaning; skipping tactical emission` |
| **momentum-scanner** | 49338539657 | 2026-12-14T16:43:50Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T16:44:40.9916295Z Fetched 0/21 symbols` |
| **money-ready-registry-gate** | 48443131235 | 2026-12-10T00:49:32Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-10T00:51:08.1800083Z ci_gate_money_ready_vs_registry: no MONEY_READY classes — PASS` |

## Finding 1 — the gatekeeper A/B "OLD" arm never trains the OLD bundle (issue #2305)

`ml-gatekeeper-train-ab.yml` expands a 2-arm matrix, `{drop: 'false', bundle: 'gatekeeper_old.joblib'}` and
`{drop: 'true', bundle: 'gatekeeper_new.joblib'}`, and hands `ML_GATE_DROP_LEAKAGE: ${{ matrix.arm.drop == 'true' && '1' || '' }}` to the train step — an **empty string** for the OLD arm. But
`_drop_leakage_enabled()` (`ml_gatekeeper/gatekeeper.py:95-104`) is documented "ON by default ... explicitly
disable with ML_GATE_DROP_LEAKAGE=0|false": empty is not `0|false`, so it returns True.

Run 49154937286 (2026-12-13, success) job `train (false, gatekeeper_old.joblib, OLD (leakage features present))`:

- `2026-12-13T19:45:27.3145170Z   ML_GATE_DROP_LEAKAGE = ` (blank)
- `2026-12-13T19:45:27.3145496Z   leakage_dropped       = True`
- `2026-12-13T19:45:27.3145810Z   target bundle         = gatekeeper_new.joblib`
- `2026-12-13T19:45:27.3179574Z [train_gatekeeper] renamed gatekeeper_model.joblib -> gatekeeper_new.joblib (leakage_dropped=True)`
- `2026-12-13T19:45:28.8713365Z No bundle changes to commit` (it `git add -f gatekeeper_old.joblib`, which did not change)

The Verify step passes because it asserts only the flag on the pre-existing file:
`2026-12-13T19:45:27.8659685Z gatekeeper_old.joblib: leakage_dropped=False expected=False trained_at=2026-11-11T19:28:37.374158Z n_features=32`.
Same `trained_at` on 2026-12-12 (49017784937), 2026-12-11 (48861179225), 2026-12-10 (48631276568) — each also
printed `ML_GATE_DROP_LEAKAGE = ` blank → `leakage_dropped = True` → `target bundle = gatekeeper_new.joblib`.
Both matrix jobs produce byte-identical fold tables (Fold 1 `AUC=0.564 lift= +5.6%` … Fold 12) and the same
`Hold-out AUC: 0.655`, and race to write `ml_gatekeeper/models/gatekeeper_new.joblib` (19:45:27 vs 19:45:42).
So the A/B router compares a daily-retrained NEW bundle with an OLD bundle frozen at 2026-11-11.

## Finding 2 — momentum-scanner's tracked-picks generator fetches 0/21 symbols in 29 of 30 runs (issue #2306)

`momentum-scanner.yml` (cron `41 */4 * * *`) runs `genome/mutation_lab/generate_tracked_picks.py`, which
fetches 21 Binance symbols and runs 5 strategies. Run 49338539657 (2026-12-14T16:43:50Z, success):

- `2026-12-14T16:44:40.9916295Z Fetched 0/21 symbols` (21 preceding `[--] <SYM>: no data` lines)
- `2026-12-14T16:44:40.9916527Z   [quiet] cross_agg_battleground_hybrid: no signals` (all 5 strategies)
- `2026-12-14T16:44:40.9917747Z   TOTAL: 0 picks from 5 strategies`
- `2026-12-14T16:44:40.9920690Z **No picks generated** ? market conditions don't meet any strategy's entry criteria. This is expected and means filters are working correctly.`

29 of the 30 most recent runs on `momentum-scanner.yml` (48401176606 2026-12-09T20:44Z → 49338539657) print
`Fetched 0/21 symbols` + `TOTAL: 0 picks from 5 strategies`; the only exception 49290332015 (2026-12-14T12:51:13Z)
prints `Fetched 21/21 symbols` and `TOTAL: 8 picks from 5 strategies`.

Cause in the same log (Check Outcomes step), and on main:
- `2026-12-14T16:44:41.6107060Z WARNING: api_failover import failed (module 'importlib' has no attribute 'util'), falling back to Binance-only`
- `2026-12-14T16:44:41.6108364Z WARNING: Binance price fetch from https://api.binance.com failed: HTTP Error 451: `
- `audit_dashboard/check_top_picks_outcome.py:21` is `import importlib, types` and :24 uses `importlib.util.spec_from_file_location(...)` (the only such import pattern in `*.py`; 149 other files import `importlib.util`).
- `genome/mutation_lab/generate_tracked_picks.py:48` hard-codes `BINANCE_BASE = "https://api.binance.com"` and `:74` is a bare `except Exception: return None`, so a runner geo-block becomes `[--] SYM: no data`.

## Per-row notes

- **ml-gatekeeper-train-ab** (49154937286, schedule): warning — Finding 1. Training itself is real: 3,500 closed picks, 12-fold CV, `Hold-out AUC: 0.655`, `[main c22f9ee901c]` refresh commit, `Pushed successfully on attempt 1`.
- **ml-health-monitor** (49284421475, schedule): advisory report runs and reports the real state — `Summary: 2/8 systems healthy`, six `⬛ … [OFFLINE]` (ML Crypto Predictor, Battleground A/B/C, Crypto ML Edge, RL Agent). Same 2/8 in the 06:28Z run (49227299125). Warning only, not filed.
- **ml-model-autotraining** (49290041035, schedule): gate evaluated, `Total resolved: 23` (< 50) and `No existing models`/`No quality models`/`No risk models` → `Training not needed. Skipping.` Prior runs print 4 or 23 resolved, always < 50 (49189032946, 49148596954, 49078761553, 49232111900, 49111223449). Warning only, not filed.
- **ml-staleness-watchdog** (49299977219, schedule): freshness assert ran and uploaded a 636-byte report; `Summary: 10 fresh, 0 stale, 2 missing, 0 skipped` with `[MISS] ml_gatekeeper/models/gatekeeper_model.joblib` and `[MISS] ml_crypto_predictor/enhanced_models/feedback_training_report.json`; green because only stale fails. Same 2 MISS on 2026-12-13 (49116608182). Warning only.
- **ml-strategy-reviver** (49332589365, schedule): 8 picks merged into `active_picks.json` (total=34, foreign preserved=26), commit `978a3d6f`, pushed attempt 2 after a fetch-first reject + rebase. Clean.
- **model-picks-emission** (49192707916, schedule): warning — `price series empty after cleaning; skipping tactical emission` (same on 2026-12-13, 49051640546), `model picks are 71.8h old (> 48h)`, `merged 0 new picks`, commit step `no changes`. Candidate finding, not filed this tick.
- **momentum-scanner** (49338539657, schedule): warning — Finding 2. `TOTAL: 0 momentum picks from 4 new symbols` in the first step too.
- **money-ready-registry-gate** (48443131235, workflow_dispatch 2026-12-10): not a scheduled workflow (push/pull_request path gate on 5 paths + dispatch; 24 runs all success). Gate really ran but passes vacuously: `ci_gate_money_ready_vs_registry: no MONEY_READY classes — PASS` with 4 `DSR gate SKIPPED` warnings (UNKNOWN, MEME, PENNY_STOCK, MUTUAL_FUND) and `FRED_API_KEY not set` in the run env. Warning only.

Row verdicts in `data/workflows.json` are generator-owned and were not edited; the warning rows stay
GREEN_VERIFIED in the index pending #2305/#2306.

## Not done

- No code PR for #2305 or #2306 (fixes are small and specified in the issues: OLD arm `'0'` + trained_at assert; `import importlib.util`, second venue, fail on 0/N).
- No merges or reviews of PRs #2284 / #2278; no issue comments on #2302, #2300, #2297, #2296, #2293, #2292, #2290, #2289, #2303, #2304; no follow-up on the model-picks-emission candidate.
- `data/*.json` and tracker sheet not edited.
