# Correction: the 48/day tier is 672 runs/day, not 768 — and delivery is 100.7%, not 88%

**Measured 2026-12-10T13:33Z** with zero API quota: cadence from `raw.githubusercontent.com/.../main/.github/workflows/*.yml`,
runs from the unauthenticated per-IP bucket.

## What I got wrong last cycle

The census said the "every 30 minutes" tier was **16 workflows × 48 = 768 runs/day**. It is **672**, because three of the
sixteen do not run every 30 minutes any more:

| workflow | live cron | live runs/day | census said |
|---|---|---|---|
| `claude-gainer-short-term` | `41 */2 * * *` | **12** | 48 |
| `claude-gainer-ml-live` | `23 */2 * * *` | **12** | 48 |
| `gainer-predictor` | `3 * * * *` | **24** | 48 |
| the other 13 | `<two minutes>,* * * *`-style | 48 each | 48 |

**Overstatement: 96 runs/day on this tier alone.**

## Why it happened — and the rule it gives

The census parsed `WORKFLOWS/<slug>/workflow.yml`, the **stored corpus copy**. That copy is a snapshot, and for these three it
predates a deliberate halving of their crons. The corpus itself says a stored copy is "a snapshot, never a live mirror" — I
quoted that and then computed a live figure from it anyway.

**Rule:** derive cadence from `raw.githubusercontent.com/<repo>/main/.github/workflows/<file>` (zero quota, always current),
not from the stored snapshot. Minute fields drift too: `cross-aggregator` is stored as `40,10` and live as `31,1`,
`momentum-catcher` stored `45,15` / live `42,12`.

## Delivery, against the correct denominator

| | |
|---|---|
| runs delivered in the last 24 h (16 workflows) | **677** |
| runs asked, corrected | **672** |
| delivery | **100.7%** |

My earlier "88%" divided 677 by the inflated 768. Against the real ask, these crons are honoured essentially perfectly — a
workflow occasionally runs slightly more than asked (dispatch, re-runs), never less.

## What this does to the headline

The published **3,469 runs/day across 343 scheduled workflows** is derived from stored snapshots and is therefore an **upper
bound**. This tier alone was 12.5% too high (96 of 768). I have not re-derived all 343 from raw (343 fetches), so the honest
statement is: *≤ 3,469 runs/day, with at least 96 of the overstatement identified and named.*
