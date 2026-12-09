# ci-tests — VALIDATED FIX (2026-12-09)

**Verdict: GREEN_VERIFIED** — run success *and* the effect present *and* a cited log line.

## Defect
Two tests failed on every push and PR, on both interpreters:

```
FAILED tests/test_holdout_power.py::test_committed_holdout_power_artifact_is_current
FAILED tests/test_panel_filename_guard.py::test_repository_is_clean
  E  Left contains one more item: 'alpha_engine/fu_multi_trend.py:101 cache = os.path.join(CACHE,
     "%s_1d.csv" % sym.replace("=", "_"))'
```

The panel-filename failure was a **false positive on a documented design**: `CACHE` is
`data/cache/fu_multi_trend`, deliberately outside `hub_scan` so a fetch cannot move a published panel's first bar
(the file's own docstring, L41-43).

## Fix
- `398cf2fc33e2` — annotate `fu_multi_trend.py:101` with the guard's documented escape
  `# panel-filename-ok: <why>`. **No code changed**; the reason is recorded at the site.
- `de83c3654008` (peer, #1744) — the holdout test compared live ledger numbers byte-for-byte; replaced with
  stable-keys equality + a digest + a 7-day rotation bound.

## Validation — run 48260185768 (success, both legs, zero failed steps)
```
tests/test_holdout_power.py::test_committed_holdout_power_artifact_is_current PASSED [ 49%]
tests/test_panel_filename_guard.py::test_repository_is_clean PASSED      [ 65%]
= 10362 passed, 68 skipped, 87 deselected, 2 xfailed, 1 xpassed in 409.12s (0:06:49) =
```
Effect present: both formerly-failing tests pass **by name** in the gating step, on 3.11 and 3.12.

Also validated: `48265546211` — success both legs after the xdist revert (`ba4d8dbb5a71`), proving the serial matrix
is the working configuration.

## Correction on the record
The 60.73% failure rate was a **coin flip** on `kyt_preregistrations.json` churn, not a code defect: the same
workflow was green at 06:12 / 06:19 / 06:40 and red at 06:26 / 06:27, all before #1744 landed.
