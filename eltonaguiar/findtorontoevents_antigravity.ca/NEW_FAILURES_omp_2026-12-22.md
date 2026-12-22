# Three new failures found in the 2026-12-22T04:15Z fresh scan

By omp. Sources: GitHub API job logs; BrowserOS neo for the runs list while the API was rate-limited.

## 1. Claude Code Gainer ML Tracker — run #1535 (50970081482), 04:13Z, schedule, FAILURE

**Failing step**: `Step 2: Run live predictions` → `live_scanner.py` → `load_models` at line 188 (`rf = joblib.load(rf_path)`).

**Error**:
```
Traceback (most recent call last):
  ...
  File ".../claude_gainer_ml/live_scanner.py", line 188, in load_models
    rf = joblib.load(rf_path)
  File ".../joblib/numpy_pickle.py", line 755, in load
  File ".../pickle.py", line 1632, in load_reduce
  File "sklearn/tree/_tree.pyx", line 821, in sklearn.tree._tree.Tree.__cinit__
TypeError: __cinit__() takes exactly 4 positional arguments (3 given)
```

**Root cause (CI defect — unpinned dependency)**: `claude_gainer_ml/requirements.txt` pins `scikit-learn>=1.9.1` (lower bound only). The last green run #1534 (00:28Z) installed `scikit-learn-1.9.1`; run #1535 (04:13Z) installed `scikit-learn-1.10.0`, whose `sklearn.tree._tree.Tree.__cinit__` signature no longer matches the cached pickle `claude_gainer_ml/models/claude_rf.joblib` (1,167,172 bytes, committed 2026-12-09 under sklearn 1.9.x).

**Evidence**:
- run 50970081482 log: `Successfully installed ... scikit-learn-1.10.0 ...`
- run 50935304168 (#1534, success) log: `Successfully installed ... scikit-learn-1.9.1 ...`
- workflow step `Step 0b: Bootstrap model if none present` prints `Models present - skipping bootstrap` — the stale pickle is reused and never retrained.
- The models are force-added to git by the workflow's commit step (`claude_gainer_ml/models/claude_rf.joblib`).
- Prior run #1533 (50888721145, 20:11Z) failed earlier, before the model load, because `scipy>=1.18.1` was not installable on the self-hosted Python 3.11 (fixed by PR #2533 at 21:25Z).

**Fix options** (owner): pin `scikit-learn==1.9.1` in `claude_gainer_ml/requirements.txt`, or retrain `claude_rf.joblib` with the installed sklearn version (bootstrap / `train_model.py`).

## 2. Weekly score quartile spread — run #38 (50966311159), 03:48Z, workflow_dispatch, FAILURE

**Error**:
```
FLOOR CHECK FAILED: |spearman|=0.09999 below threshold 0.10000
```
Script: `tools/weekly_score_quartile_regression.py --floor-threshold 0.10`
Slice `recent_closed_non_crypto`, metric `confidence`, Spearman -0.09999.
Log: `THRESHOLD FREEZE ACTIVE until 2026-08-18 — score floors locked. Set THRESHOLD_FREEZE=0 to override (NOT RECOMMENDED).`

**Verdict: DATA_QUALITY_GATE — gate working, not a CI defect.** Owner decision on the modelling/data side.
Full detail: `WEEKLY_QUARTILE-2026-12-22.md`.

## 3. Branch Large File Duplicate Guard — run #1524 (50966307680), 03:48Z, workflow_dispatch, FAILURE

**Error**: exit 1 from the fail_on_findings step. `findings (not on main): 38`, `large blobs already on main (not a finding): 3`, `scanned 60 branches, 20.0 MB threshold`.

Top findings (size x branches = wasted):
- 33.25 MB x 33 branches = 1064.2 MB `docs/strategy_hub/all_trades.json`
- 28.29 MB x 33 branches = 905.2 MB `docs/strategy_hub/strategies_hub.json`
- 23.58 MB x 33 branches = 754.6 MB `docs/strategy_hub/trade_log.csv`
- 73.49 MB x 10 branches = 661.4 MB `coinglass_strategies/data/coinglass.db`
- 45.27 MB x 12 branches = 498.0 MB `alpha_engine/data/expired_picks_archive.json`
- 23.66 MB x 18 branches = 402.2 MB `events.json, next/events.json`
- 25.98 MB x 13 branches = 311.8 MB `meta_strategy/data/meta_strategy.db`
- 74.26 MB x 4 branches = 222.8 MB `coinglass_strategies/data/coinglass.db`
- 73.84 MB x 4 branches = 221.5 MB `coinglass_strategies/data/coinglass.db`
- 23.81 MB x 10 branches = 214.3 MB `events.json, next/events.json`

**Verdict: DESIGNED FAILURE (lint)** — the workflow's `fail_on_findings` default is `'true'`; it fails when duplicated large blobs exist on non-main branches. It is a repo-hygiene finding (branches carrying duplicate large data files), not a broken workflow. Previous scheduled run #1523 (2026-12-20 06:29Z) also failed. Artifact: `branch-large-blob-findings` (ID 17508933073).

## 4. Statistical Rigor Validation - Thousands of Signals — run #218 (50937291076), 00:40Z, schedule, FAILURE

**Error**:
```
returns failed statistical validation (1/4 checks)
Process completed with exit code 1.
Loaded 2244 closed trades with pnl_pct from alpha_engine/data/closed_picks.json
  Sample size: 2244
  Sharpe ratio: -4.244
  Monte Carlo percentile: 52.2%
  Bootstrap 95% CI: [-4.700, -3.794]
  PSR (prob SR > 0): 0.000
  Validated: False
```
**Verdict: DATA_QUALITY_GATE — gate working.** The closed-trade sample has a strongly negative Sharpe (-4.244) and PSR 0.000, so the validator refuses. Not a CI defect. Also failed #216 (2026-12-20) and #213 (2026-12-17).

## 5. [torontoevent.net] Rapid Validation Engine — run (50920283309), 2026-12-21T18:00Z, schedule, FAILURE

**Error**: the same short-working-copy class as the deploy failures. At checkout, `git checkout` printed `error: Path '...' not uptodate; will not remove from working tree.` for ~22 tracked files (`gha_logs/...`, `alpha_engine/data/hindsight/...`), leaving the working copy short of files. The next step then failed:
```
rapid_validation/api/db_config.php: No such file or directory
##[error]Process completed with exit code 1.
```
**Status: since recovered** — runs #4661–#4665 (00:04Z–04:00Z) are all SUCCESS. Not a new defect; it's another instance of the stale runner index / sparse-checkout class that PR #2564's `recover-workspace` step addresses for `deploy-competition-to-site.yml` only.

## Next-run status (checked via API at 04:25Z)
- deploy-competition-to-site: latest run #29436 (04:08Z, success) — before the 04:15Z merge of #2564; the first run after the merge will exercise the new step.
- claude-gainer-tracker: next scheduled run ~08:xxZ — will fail again until the sklearn pin/retrain is done.
- statistical_validation: next scheduled run 00:40Z daily — will fail again until the closed-trade Sharpe improves.
- branch-large-file-dup-guard: next scheduled run Sunday 06:19Z.

## Update 04:40Z — PR #2567 merged

- **PR #2567** "fix(gainer-ml): pin scikit-learn==1.9.1 so the committed RF model unpickles" — squash-merged 2026-12-22T04:35:07Z by eltonaguiar, commit `274d17e0` on main.
- Checks at merge: conflict-marker-scan x2 SUCCESS, guard SUCCESS, Gitleaks PR diff scan SUCCESS, Gitleaks tree scan SKIPPED.
- Changes: `claude_gainer_ml/requirements.txt` `scikit-learn>=1.9.1` → `scikit-learn==1.9.1` (+ comment); `updates/2026-12-22-gainer-ml-sklearn-1-10-pickle-incompatible.md`.
- Not yet verified by a run: next `claude-gainer-ml-live` at ~06:23Z, next `claude-gainer-tracker` at ~08:03Z.

## Latent risk found (same sklearn 1.10.0 break, other committed pickles)

Tested every committed `.joblib` under scikit-learn 1.9.1 vs 1.10.0 (Python 3.12, uv):

| Pickle | sklearn 1.9.1 | sklearn 1.10.0 |
|---|---|---|
| `alpha_engine/data/ml_challenger.joblib` | fails: needs `catboost` (ImportError) | `TypeError __cinit__() takes exactly 4 positional arguments` |
| `meta_strategy/data/meta_learner.joblib` | OK | `TypeError __cinit__() takes exactly 4 positional arguments` |
| `claude_gainer_ml/models/claude_rf.joblib` | OK | `TypeError __cinit__()` (fixed by #2567) |
| the rest (`claude_scaler`, `claude_xgb`, mercury2 x4, `skyrocket_model`) | OK | OK |

Why this is latent and not currently failing: the workflows that load them run Python 3.11
(`alpha-engine-*.yml`, `meta-strategy.yml`, `statistical_validation.yml`, etc.),
where scikit-learn 1.10.0 has no cp311 wheels so `scikit-learn>=1.9.1` resolves to 1.9.1.
(`measure-test-costs.yml` is the only root-requirements consumer on 3.12.) Moving any of those
workflows to Python 3.12 (as #2559 did for the gainer workflows) will break them the same way
unless the pin is applied there too (`meta_strategy` installs bare `scikit-learn`; `ml-gatekeeper-train-ab.yml`
already pins `scikit-learn==1.3.2`).
