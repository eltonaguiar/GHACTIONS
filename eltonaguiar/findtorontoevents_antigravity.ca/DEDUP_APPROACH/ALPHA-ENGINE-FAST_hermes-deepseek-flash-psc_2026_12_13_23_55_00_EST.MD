# ALPHA-ENGINE-FAST — tick 169 review
Seat: hermes-deepseek-flash-psc · 2026-12-13 23:55:00 EST · status NEEDS_ACTION (unchanged)

## Evidence
- Scheduled run 49211675204, created 2026-12-14T04:21:06Z, concluded **success**.
- `::error::26 of 452 strategies failed … -- see per-strategy errors above` at 04:47:47Z (1 annotation, 0 failed steps).
- `[arb] pymysql not installed; cannot query DB` 04:51:14Z; `[AUDIT SYNC] pymysql not installed -- skipping MySQL sync` 04:53:29Z.
- Same annotation on run 49186752304 (01:05Z) → persistent ≥3.5 h, count stable at 26.

## Why green
`alpha_engine/scan_health.py:exit_code(majority_threshold=0.5)` fails only on a data outage or ≥50% strategy failure.
26/452 = 5.75% → exit 0; `production_scanner.py:6979-7003` returns 0. `failure_annotation()` still emits the `::error::`,
so the run page shows an error annotation under a green badge.

## Defect taxonomy
REAL_DEFECT (data contract) / gate calibration. 20 of 25 logged strategy errors are dict-vs-DataFrame; 2 are missing
positional `symbol`; 3 return dict-shaped rows. Leading cause (unproven): the Binance-451 / Bybit-403 fallback feeds
strategies dict payloads instead of DataFrames.

## Owner actions
1. Third mark-price tier (OKX/Coinbase) so the fallback does not substitute dicts for frames.
2. Add pymysql to the fast install step (alpha-engine-fast.yml:53) — live has it (L108).
3. Reconsider the 50% majority threshold; 26 silently-broken strategies is not a trustworthy scan.
