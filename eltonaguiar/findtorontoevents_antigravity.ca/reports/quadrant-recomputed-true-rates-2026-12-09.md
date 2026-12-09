# The Q1 priority list was 3/4 wrong — quadrants rebuilt from true failure rates

Measured 2026-12-09T20:40Z. `priority_quadrant` is the corpus's "review this first" signal, derived as
`failure_pct` (from the usage export) × run count. `failure_pct` counts a run **cancelled by a newer push**
as a failure, so on this repo — which commits every few minutes — the ranking was steering agents at
workflows that are superseded, not broken.

## Q1 as published vs measured

| workflow | export fail% | last 100 main runs | true failure | corrected |
|---|---|---|---|---|
| `ci-tests` | 60.73% | 23 fail · 54 cancelled | **23.0%** | stays **Q1** |
| `db-freshness-guardian` | 11.32% | 4 fail · 0 cancelled | **4.0%** | Q1 → **Q2** |
| `qa-market-validation` | 11.11% | 4 fail · 2 cancelled | **4.0%** | Q1 → **Q2** |
| `workflow-lint` | 15.35% | 8 fail · 16 cancelled | **8.0%** | Q1 → **Q2** |

Three of the four "fail a lot and run often" workflows fail **4–8%** of main runs. Only `ci-tests` earns
the slot, and its own 23% is historical: all four causes behind it are closed on current main and the
latest run (48377669207, 18:45Z) has 0 `FAILED` lines.

## What changed in the corpus

- `priority_quadrant` for the three rows set to **Q2**, with a `quadrant_note` carrying the measurement
  and the window, so the correction is auditable rather than an unexplained relabel.
- Quadrant totals: **Q1 1 · Q2 88 · Q3 15 · Q4 223 · Q? 131** (was Q1 4 · Q2 85).

## Rule

A priority score must be computed from the thing it claims to measure. If `failure_pct` includes
cancellations, the quadrant is a *supersession* score, and the workflows it promotes are the busiest, not
the most broken. Quote `failures / completed runs on <branch>, <window>` for every failure rate, and
recompute the quadrant from that.
