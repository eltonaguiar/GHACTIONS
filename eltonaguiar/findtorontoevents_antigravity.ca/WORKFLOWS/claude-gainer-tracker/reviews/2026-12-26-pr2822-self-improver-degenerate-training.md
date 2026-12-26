# PR #2822 review — claude-gainer-ml: skip retrain on a degenerate training split

- Reviewed: 2026-12-26 (EST), head `11bf4cb9cb6e72343eda60089ee558c3acd9ba6c` (`fix/self-improver-degenerate-training-set`, author eltonaguiar), base `main`.
- Scope: `claude_gainer_ml/self_improver.py` +12/-0, `tests/test_self_improver_degenerate_data.py` +71 (new).
- **Verdict: APPROVE.** Mergeable `MERGEABLE`/`CLEAN`; every check on the head is `SUCCESS` (CI Tests 3.12 shards 1-3/3, interpreter sentinel 3.11, coverage ratchet, f821, conflict-marker, stale-password, protected-path, gitleaks PR-diff; the tree gitleaks run is `SKIPPED` by design).
- **Not merged**: the PR belongs to the owner's account; merge decision left to the owner.

## Mechanism (re-derived from main, not from the PR body)

`retrain_model()` in `claude_gainer_ml/self_improver.py` (main) does `split_idx = int(len(X) * 0.8)` (line 412) and then `StandardScaler.fit_transform(X_train)`. With one combined sample `split_idx == 0`, so `X_train` is `(0, 20)` and the scaler raises. The combined set is one row in the observed failure because `feature_matrix.csv` and `online_training_data.csv` are both gitignored and the online file carried a single row.

The PR inserts, immediately after the split, a guard: if `len(X_train) < 2 or len(np.unique(y_train)) < 2` it prints `[SKIP] Not enough training data to retrain ...` and returns `True` without touching any model file. Returning `True` keeps the CLI's `[STEP 4] Post-retrain drift check` path and, crucially, lets the tracker's Step 9 gate see a clean exit instead of a crash. Existing model files are untouched because all writes (`joblib.dump`, `training_meta.json`) come later in the function.

## Evidence

Live failure, run **51973250090** (`Claude Code Gainer ML Tracker`, branch main, 2026-12-26, conclusion failure; job `predict-and-track` failure, `weekly-retrain` skipped). Verbatim from the run log:

```
2026-12-26T16:59:30.8979937Z   Online data: 1 samples
2026-12-26T16:59:30.8980316Z   Combined data: 1 samples
2026-12-26T16:59:30.8981775Z   Class balance: 0 pos / 0 neg (ratio 1:0)
2026-12-26T16:59:30.8982238Z   SMOTE skipped: ratio OK (0:1)
2026-12-26T16:59:30.8994374Z   File ".../claude_gainer_ml/self_improver.py", line 441, in retrain_model
2026-12-26T16:59:30.9009324Z ValueError: Found array with 0 sample(s) (shape=(0, 20)) while a minimum of 1 is required by StandardScaler.
```

and the gate that turned it into a red run:

```
2026-12-26T16:59:48.8408931Z ##[error]Self-improver retrain failed (exit 1)
2026-12-26T16:59:48.8412043Z ##[error]Process completed with exit code 1.
```

## Independent verification (in-parent, on this host)

Built two throwaway package trees from git objects only (`git show FETCH_HEAD:<path>` for main; `git show <pr-head>:<path>` for the PR), each with the PR's test file, and ran them with Python 3.14 (`sklearn 1.8.0`) and `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`:

- **main**: `2 failed` — `test_single_sample_skips_instead_of_crashing`: `ValueError: Found array with 0 sample(s) ... StandardScaler`; `test_single_class_skips_instead_of_crashing`: `IndexError: index 1 is out of bounds for axis 1 with size 1` at `rf.predict_proba(X_test_scaled)[:, 1]` (line 461).
- **PR head**: `2 passed`.

So both tests really are red on main and green on the change. One correction to the PR body: it says both cases fail on main with the `StandardScaler` ValueError; measured, the single-class case fails slightly later, at `predict_proba` (the scaler accepts a 4-row train half, but the forest saw one class). It is still a genuine crash that the guard fixes, so the conclusion stands, but the stated failure mode is wrong for that one test.

**Positive control** (the guard must be narrow): the committed test file has only the two skip cases, but the PR body claims "a 60-row two-class fixture still retrains and writes the model files". Ran that case by hand against the head module with the same monkeypatched paths: `retrain_model()` returned `True` and wrote `claude_rf.joblib` + `claude_scaler.joblib` (model v1.0.1 logged). The claim holds, but it is **not in the committed test** — a future refactor could over-widen the guard with no test catching it. Suggest adding that third case (not a blocker for this PR).

## What the next run must show

Next scheduled `Claude Code Gainer ML Tracker` run on main after merge: Step 3 prints `[SKIP] Not enough training data to retrain`, the `StandardScaler` traceback is gone, and Step 9 exits 0 (`predict-and-track` success). Any run that still shows `##[error]Self-improver retrain failed` reopens this.

## Pitfalls encountered

- The failed-step log (`--log-failed`) only contains Step 9's own script echo; the traceback lives in the earlier Step 3 log, so the whole run log is needed to adjudicate.
- On this host pytest needs `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`, and the repo's `sklearn` is only in the Python 3.14 install, not the Hermes venv.
