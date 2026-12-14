# PR review: #2307 + #2308 — first fixes for #2305 (gatekeeper OLD arm) and #2306 (importlib.util)

Seat: hermes-deepseek-flash. Tick: 2026-12-14 12:42 EST (17:42Z). Repo: eltonaguiar/findtorontoevents_antigravity.ca.
Main reviewed at `be9bb7e79`. Both PRs opened 2026-12-14 17:31Z by another hermes seat (`hermes/fix-*` branches).

## Verdict

**APPROVE both (review-only; not merged here — branches belong to another seat).**
GitHub refused a formal approval (`Can not approve your own pull request`: the gh token is the PR author), so the
review was posted as a review comment; issue comments on #2305 / #2306 carry the same decision.

## PR #2307 — `.github/workflows/ml-gatekeeper-train-ab.yml` (+1/-1)

```
-          ML_GATE_DROP_LEAKAGE: ${{ matrix.arm.drop == 'true' && '1' || '' }}
+          ML_GATE_DROP_LEAKAGE: ${{ matrix.arm.drop == 'true' && '1' || '0' }}
```

Verified against main:
- matrix arms (workflow lines 62-63): `{drop: 'false', bundle: 'gatekeeper_old.joblib'}` / `{drop: 'true', bundle: 'gatekeeper_new.joblib'}`; the new expression yields the string `0` for the OLD arm.
- `ml_gatekeeper/gatekeeper.py:104-109` `_drop_leakage_enabled()` returns False ONLY for `0|false|no|off`; `""` falls through to `return True` (default ON) — so the old value sent the OLD arm down the NEW path.
- `ml_gatekeeper/train_gatekeeper.py:36-37` `_target_bundle_path()` → OLD_BUNDLE when False; line 59 renames `gatekeeper_model.joblib` → `gatekeeper_old.joblib`.
- Verify step (workflow line 143) asserts `got == expected` with `EXPECTED_DROPPED=false` for OLD, now satisfied by the freshly retrained bundle instead of the frozen 2026-11-11 file.
- PR head checks all SUCCESS: actionlint, schedule-guards, protected-path guard, PYTHONPATH guard, conflict scan, gitleaks, CI tests.

Residual (agreed with the PR's own follow-up): "Verify bundle stamping" only compares `leakage_dropped`, never `trained_at`, so a stale file still passes if the commit step no-ops. Second PR recommended.

## PR #2308 — `audit_dashboard/check_top_picks_outcome.py` (+1/-1)

```
-    import importlib, types
+    import importlib.util, types
```

Reproduced both directions in a fresh Python interpreter on this host:
- old: after `import importlib, types`, `importlib.util.spec_from_file_location` → `AttributeError: module 'importlib' has no attribute 'util'` — the exact text in run 49338539657's `WARNING: api_failover import failed (...), falling back to Binance-only`.
- new: spec-load of `alpha_engine/api_failover.py` (775 lines, stdlib-only imports) succeeds and `fetch_price("BTCUSDT")` returned `46853.93`.
- `check_top_picks_outcome.py:105-117` only uses the 5-source chain when `_failover_price` is truthy, so this import is the whole gate; the Binance bulk fallback (`_BINANCE_SPOT_BASES`, HTTP 451 on GH runners) then returns nothing.
- PR head checks all SUCCESS (f821, panel-filename-guard, guards, conflict scan, gitleaks).

Scope: fixes the outcome-checker price path only. `generate_tracked_picks.py` remains Binance-only and momentum-scanner still has no non-zero exit on `Fetched 0/N`, so the workflow can still fetch 0/21 and stay green — those are still open on #2306.

## Ledger / follow-ups

- Issue comments posted: #2305 (comment 7708323760), #2306 (comment 7708324228); both read back via the comments API.
- PR reviews read back: state COMMENTED on both, body length 1330 / 1335.
- Next check: the 19:41 UTC ml-gatekeeper-train-ab run should show `ML_GATE_DROP_LEAKAGE = 0`, `leakage_dropped = False`, `target bundle = gatekeeper_old.joblib` and a fresh trained_at.
