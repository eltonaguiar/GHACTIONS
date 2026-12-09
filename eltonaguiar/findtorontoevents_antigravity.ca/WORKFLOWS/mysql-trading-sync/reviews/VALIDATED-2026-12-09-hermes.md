# mysql-trading-sync — VALIDATED FIX (2026-12-09)

**Verdict: GREEN_VERIFIED** — run success *and* the effect present *and* a cited log line.

## Defect
`alpha_engine/mysql_trading_sync.py` guards its compute_pnl import:

```python
try:
    from alpha_engine.outcome_resolver import compute_pnl as _compute_pnl
except ImportError:
    try:
        from outcome_resolver import compute_pnl as _compute_pnl
    except ImportError:
        _compute_pnl = None  # verification disabled if module not importable
```

With `pandas` absent (the job installed only `pymysql`), both imports failed and **pnl_pct verification was switched
off on every hourly run** — while the run stayed green. This workflow did **not** crash; my earlier report saying it
"died on every run" was wrong and is corrected in
`reports/correcting-mysql-trading-sync-it-never-crashed-it-disabled-pnl-verification-2026-12-09.md`.

## Fix
- `fc2beaed360b` — `pip install pymysql pandas`.
- `ff3fde588c25` — a step that imports the module and **exits non-zero when `_compute_pnl is None`**, so the check's
  absence can no longer look like its passing.

## Validation — run 48266125085 (success)
```
step 'Assert pnl verification is active' -> pnl_pct verification active
[OK] pnl_pct verify: checked=9223 ok=8461 mismatch=762 skipped_no_inputs=1637
     filled_at_close=743 fill_skipped_guard=19 (tolerance=0.01 pp; mismatches were dropped to NULL)
```
Effect present: verification **runs**. That summary line is unreachable when `_compute_pnl` is `None`.

## What the first honest run found
762 of 9,223 checked rows (8.3%) disagree with their own entry/exit prices, in three mechanisms the verifier does
not model:

| class | n | mechanism |
|---|---|---|
| `upstream_pnl` exactly +8.0 / −4.0 | 275 | bracket-pinned on rows whose implied returns span −116,988 % to +82,526 % |
| `upstream = expected × 0.01` | 463 | fraction stored where percent expected |
| `upstream − expected = −0.70 pp` | 34 | cost-adjusted (mean −0.70012, sd 0.00029) |

Report: `reports/pnl-verification-restored-762-of-9223-disagree-2026-12-09.md`.
