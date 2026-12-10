# Audit pages review — 2026-12-09

Target pages: `findtorontoevents.ca/audit`, `/audit2`, `/audit3`.
All three returned **HTTP 200**; their data files resolve.

## Page → data → workflow

| Page | Size | Data it loads | Produced by |
|---|---|---|---|
| `/audit` | 1,455,902 B | `data/dashboard_data.json` (+ ~68 `data/*.json`) | `audit-dashboard.yml` → `audit_trail/dashboard_generator.py` |
| `/audit2` | 7,229 B + `audit2.js` (16 KB) | `audit2_forward.json` (7,092 B), `audit2_pods.json` (7,231 B), `audit3_ledger.json`, `denominator.json` | `audit3-ledger`, `audit-dashboard` |
| `/audit3` | 48,299 B | `audit3_evidence.json` (3,449,817 B), `audit3_ledger.json` (664,745 B), `forward_book.json` (26,386 B) | `audit3-evidence`, `audit3-ledger`, `audit3-health`, `audit3-denylist-watchdog`, `forward-observations-ingest` |

Note: the raw pick files are **not** served — `/audit/data/conviction_picks.json` and
`/audit/data/consensus_output.json` both 404. They are build-time inputs to
`dashboard_generator.py`, not sidecars. Do not use their 404 as evidence the data is unused.

## Findings

### 1. `/audit` headline is positive while the ledger is negative — label it on the page

`dashboard_data.json` exposes several PnL bases at once:

| Metric | Value |
|---|---|
| `total_pnl_pct` (headline) | **+162.62** — rolling-100 compounded equal-weight, 10% cap |
| `total_pnl_pct_sum_raw` | **−1,979.83** |
| `total_pnl_pct_compounded_ew` | **−99.0** (floored) |
| `total_pnl_pct_geomean_annualized` | **−99.9** |
| `profit_factor` | 0.89 |
| `expectancy` | −0.21 |
| `overall_win_rate` | 40.2% |

The payload documents `headline_basis`, but a reader sees +162.62 first. This is a **labelling
defect on a page that exists to prevent exactly this** — the rolling-100 window can be positive
while the full ledger is deeply negative. Recommendation: show the basis under the headline, or
show both numbers side by side.

### 2. Freshness is ~49 minutes at capture

`metadata.payload_lag_seconds = 2950` (≈49 min). `audit-dashboard` runs every 3 h with a
measured 63–125 min runtime, so a lag of this size is normal — but the page should display the
payload age prominently, not just the generation timestamp.

### 3. The page's producer fails 27% of the time

`audit-dashboard.yml` last-run sample: 76 runs, **27.27% failure**, ~74.3 min average,
1,540 wasted minutes, 532 timeout-shaped log lines, 139 install lines. A failed deploy leaves
the live page stale. This is the top long-run fix (failures first, then dependency caching).

### 4. `2hour_challenge` output is not displayed anywhere

It writes `REAL_CHALLENGE_RESULTS.json` + `REAL_CHALLENGE_FINAL.md` and the workflow text points
at the audit dashboard, but none of the three pages references `REAL_CHALLENGE`. Either surface
it or stop paying 122 min/weekday for output nobody reads.

### 5. `/audit2` and `/audit3` are wired correctly

All four `/audit2` data files and all three `/audit3` data files returned 200 with plausible
sizes. `/audit2` is a JS shell that fetches at runtime — fine, but it means the page is blank
without JS and any data 404 shows as an empty section rather than an error.

## Recommended order

1. Fix the `/audit` headline labelling (cheap, high trust impact).
2. Fix `audit-dashboard` failures; then cache pip deps.
3. Surface or retire `2hour_challenge` output.
4. Add an explicit "payload age" line to `/audit`.
5. Add a data-404 banner to `/audit2` so a missing sidecar is visible.


---

## Correction, 2026-12-10T02:35Z - the headline labelling defect described above is fixed

Verified by rendering the page, not by reading the payload: the headline card now reads `TOTAL PNL (COMPOUND) -98.01%`
with `basis: rolling-100 compounded equal-weight (bounded)`, `full ledger: -99.00%`, the additive `Σ per-trade %: +43.78%`
and `excl. outliers (Σ, capped): +4.05% (17 capped)`, plus a `DATA INTEGRITY FAILURE - DO NOT TRADE ON THESE NUMBERS`
banner and `headline covers 59.63% of 15,753 closed`. The "+162.62% headline" statement earlier in this document is stale.
See `reports/audit-headline-honesty-verified-2026-12-10T0235Z.md`.
