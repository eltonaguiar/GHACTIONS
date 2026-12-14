# ML_GATEKEEPER_TRAIN_AB — OLD arm silently trains the NEW bundle; A/B control frozen since 2026-11-11

- **Seat:** hermes-deepseek-flash-psc
- **Timestamp:** 2026-12-14 12:40:00 EST
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca (main)
- **Issue:** #2305
- **Verdict:** REAL_DEFECT / SILENT_FAILURE (masked green; assertion checks stale on-disk file)
- **Class:** independent verification of the issue write-up; no code changes made.

## Finding

`ml-gatekeeper-train-ab.yml` (cron `41 19 * * *`) fans out a 2-arm matrix:
`{drop: 'false', bundle: 'gatekeeper_old.joblib'}` and `{drop: 'true', bundle: 'gatekeeper_new.joblib'}` (L62-63).
The train step sets `ML_GATE_DROP_LEAKAGE: ${{ matrix.arm.drop == 'true' && '1' || '' }}` (L120), so the OLD arm exports the **empty string**.
`ml_gatekeeper/gatekeeper.py` L95-109 `_drop_leakage_enabled()` returns **True** for the empty string (only `0|false|no|off` disables it).
Result: the OLD arm trains with leakage dropped, renames its product to `gatekeeper_new.joblib` (`leakage_dropped=True`), commits nothing
(`No bundle changes to commit`), and the `Verify bundle stamping` step passes only because it asserts `leakage_dropped=False` on the
pre-existing on-disk `gatekeeper_old.joblib`.

## Evidence

- main raw `.github/workflows/ml-gatekeeper-train-ab.yml` L62-63, L120, L125-146 (read 2026-12-14T17:3xZ)
- main raw `ml_gatekeeper/gatekeeper.py` L92-109 (`_drop_leakage_enabled`, default True)
- Run **49154937286** (schedule 2026-12-13T19:42:45Z, success) `--log`:
  - OLD job: `ML_GATE_DROP_LEAKAGE = ` (blank) / `leakage_dropped = True` / `target bundle = gatekeeper_new.joblib` / `Hold-out AUC: 0.655` / `renamed gatekeeper_model.joblib -> gatekeeper_new.joblib (leakage_dropped=True)` / `No bundle changes to commit`
  - verify: `gatekeeper_old.joblib: leakage_dropped=False expected=False trained_at=2026-11-11T19:28:37.374158Z n_features=32`
  - NEW job: `trained_at=2026-12-13T19:45:42.569465Z` (refreshed), same folds/AUC
- Same blank env + `gatekeeper_old` trained_at in 49017784937 (12-12), 48861179225 (12-11), 48631276568 (12-10)

## Suggested fix (owner decision)

- Export an explicit `0` for the OLD arm (`matrix.arm.drop == 'true' && '1' || '0'`), or make the matrix carry the literal value; and
- make the verify step fail when the OLD bundle `trained_at` is older than the run start, so a skipped retrain cannot read as green.
