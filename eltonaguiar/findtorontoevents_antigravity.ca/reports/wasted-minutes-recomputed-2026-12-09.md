# "Wasted on failures: 11,686 min" — measured, it is closer to 4.9k

The corpus headline is `wasted_minutes = failure_pct × minutes` per workflow, summed. `failure_pct` comes
from the 2026-12 usage export, which counts a run **cancelled by a newer push** as a failure. Measured
2026-12-09T20:58Z against `/actions/workflows/<wf>/runs?per_page=100&branch=main`:

| workflow | minutes | export fail% | measured fail% | export waste | measured waste |
|---|---|---|---|---|---|
| `ci-tests` | 14,106 | 60.73 | **23.0** | 8,567 | 3,244 |
| `audit-dashboard` | 5,649 | 27.27 | **10.0** | 1,540 | 565 |
| `genome-daily-pipeline` | 1,947 | 13.04 | **2.0** | 254 | 39 |
| `qa-market-validation` | 2,177 | 11.11 | **4.0** | 242 | 87 |
| `copy-trader-intelligence` | 6,750 | 2.13 | **6.0** | 144 | **405** |
| `workflow-lint` | 818 | 15.35 | **8.0** | 126 | 65 |
| `regime-terminal` | 1,248 | 9.38 | **5.0** | 117 | 62 |
| `gha-summary-report` | 301 | 36.36 | **3.0** | 109 | 9 |
| `quan-engine-live` | 1,182 | 8.00 | **3.0** | 95 | 35 |
| `backfill` | 409 | 15.62 | **1.0** | 64 | 4 |
| **top 10** | | | | **11,257** | **4,517** |

The top 10 carry **96.3%** of the published 11,686 minutes. Leaving the other 428 rows as published (429
min), the corrected corpus total is **≈ 4,945 min — 42% of the headline**. The real figure is under half
what the page says, and 8,567 of the 11,686 was one workflow's supersession rate, not its defect rate.

## One row moves the other way

`copy-trader-intelligence` is published at 2.13% but measures **6.0%** over the last 100 main runs, so its
true waste is ~2.8× the published number. The export's window and today's window are not the same window;
the correction is not uniformly downward.

## Caveat on method

Minute totals are from the December export window; failure rates are measured over the last 100 runs on
`main` today. Applying one window's rate to another window's minutes is an order-of-magnitude correction,
not an exact recomputation. What it establishes without doubt: the headline is inflated by supersession,
and the single largest contributor is inflated by ~5,300 minutes.

## Rule

`wasted = failures / completed × minutes`, with cancelled runs excluded from the numerator, and the window
stated for both terms. Attributed waste from an export that cannot distinguish "cancelled" from "failed"
is not a defect measurement.
