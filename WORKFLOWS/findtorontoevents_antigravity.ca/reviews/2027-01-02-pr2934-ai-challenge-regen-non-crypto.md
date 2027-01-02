# Unified Audit Dashboard red: non-crypto-only active_picks fails the AI-Challenge regenerator

- Date: 2027-01-02 12:06 EST
- Workflow: `Unified Audit Dashboard` (`.github/workflows/audit-dashboard.yml`, id 281988696), schedule
- PR: eltonaguiar/findtorontoevents_antigravity.ca#2934 (branch `fix/ai-challenge-regen-non-crypto-source`, head `2e5eb7d23`)

## Symptom

From this workflow's own runs endpoint:

| run | started | attempt | conclusion |
|---|---|---|---|
| 53323118994 | 2027-01-02T16:14:56Z | 3 | failure |
| 53296290998 | 2027-01-02T12:18:15Z | 3 | failure |
| 53271144255 | 2027-01-02T08:17:11Z | 2 | success |
| 53247023953 | 2027-01-02T04:16:34Z | 1 | success |

Run 53323118994, step 5 `Auto-regenerate predictable + scanner AI-Challenge picks`, verbatim runtime lines (job 165150628456):

```
2027-01-02T16:54:34.4896303Z [WARN] No picks derived from source — refusing to overwrite existing files.
2027-01-02T16:54:34.4897117Z [INFO] Loaded 27 picks from .../alpha_engine/data/active_picks.json
2027-01-02T16:54:34.4898154Z [predictable] 0 picks (none)
2027-01-02T16:54:34.4898569Z [scanner]     0 picks (none)
2027-01-02T16:54:34.4952748Z ##[error]Process completed with exit code 2.
```

Because step 5 fails, steps 6-57 (payload build, commit, FTP deploy) are skipped. Later steps in the same run also report the consequence:

```
2027-01-02T16:55:01.5554544Z ##[error]published payload generated_at 2027-01-02T10:13:41.377571+00:00 is 6.7h old > 5.0h threshold
```

The digest entry on #2925 quoted the 6.2h freshness line for this run; the step that actually fails first is the regenerator above.

## Cause (measured)

`alpha_engine/data/active_picks.json` on main at this run: 27 picks, all non-crypto - `commodity` 10, `equity` 8, `forex` 5, `bond` 4 (symbols AAPL, TSLA, HO=F, LCID, META, AMZN, EURUSD=X, GC=F, SPY, CL=F, TLT, ZN=F, ...). `tools/regenerate_predictable_scanner_picks.py::_crypto_only()` therefore returns `[]`, both builders return `[]`, and `--write` hits the `return 2` guard. The guard conflates "source is broken/empty" with "source is healthy but has no crypto this cycle".

`audit-dashboard.yml` deliberately has no `continue-on-error` on this step ("a crash must fail the run"), so the fix belongs in the script.

## Fix (PR #2934)

`main()` now:

- source non-empty, no crypto picks -> warn `none are crypto`, keep the last good curator files, exit **0**;
- source empty -> unchanged refusal, exit **2**;
- missing source -> unchanged, exit **1**.

## Verification

- New `tests/test_regenerate_predictable_scanner_picks.py` (4 tests): non-crypto source keeps files + exit 0, empty source exits 2, crypto source writes both files, missing source exits 1.
- With the fix: **4 passed** (pytest, Python 3.14.9).
- Against the unpatched script: the non-crypto test fails (`assert 2 == 0`, stderr `[WARN] No picks derived from source`), so it catches the defect.

## Not done

- No merge (owner review).
- No workflow change.
- Does not touch the other reds in the same run: `Reject future recording-time (vintage/provenance) stamps` and the anti-overfit gate failing with `ERROR: pymysql not installed`.
