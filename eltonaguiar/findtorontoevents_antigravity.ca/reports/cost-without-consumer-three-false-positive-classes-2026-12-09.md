# Cost without a consumer: three false-positive classes, and the corrected map — 2026-12-09 (wakeup 114)

I set out to rank the 22 most expensive workflows by whether anything reads their output. The name-matching
approach produced **16 "absent from the payload" hits totalling 56,952 minutes** — and nearly all of them were wrong.

## The three trap classes, each caught in this session
**1. Different source name.** `cross-aggregator` (1,344 min) does not appear in the payload under its own name — it
appears as **`super_signals`** (338 mentions) and **`aggregated_picks`** (289). A grep for the workflow slug says
"no consumer"; the payload says it is one of the nine displayed sources.

**2. Consumed by the builder, not by the payload's text.** `baby-strat-forward-paper` (4,009 min) writes
`battleground/data/baby_strats_dashboard.json`, which `audit_trail/dashboard_generator.py` reads directly. Nothing
in the published JSON carries the string `baby_strats`; the data is folded in by the builder. Same for
`live_spike_trading` (1,459 min): `data/spike_trader_active.json` is read by `dashboard_generator.py` **and**
`universal_pick_resolver.py`.

**3. Primary output consumed, secondary outputs dead.** `live_spike_trading` also writes
`spike_trading_results.json` and `LIVE_TRADING_RESULTS.md` — both with **zero readers anywhere in the repo**. Judging
the workflow by either secondary file would have condemned a workflow that is in fact consumed.

## Corrected consumer map for the six candidates
| workflow | min | primary output | reader | verdict |
|---|---|---|---|---|
| `baby-strat-forward-paper` | 4,009 | `battleground/data/baby_strats_dashboard.json` | `dashboard_generator.py`, drift builder | **consumed** |
| `qa-market-validation` | 2,177 | `audit_dashboard/data/qa_market_validation.json` | only `tools/qa_ledger.py` — not the payload | **candidate** |
| `darwin-evolution` | 1,800 | none discoverable in the workflow YAML | ? | **candidate** |
| `live_spike_trading` | 1,459 | `data/spike_trader_active.json` | `dashboard_generator.py`, `universal_pick_resolver.py` | **consumed** |
| `copy-trader-forward-test` | 1,384 | `alpha_engine/data/portfolio_copytrader.json` | 9 `alpha_engine/*` modules | **consumed** |
| `cross-aggregator` | 1,344 | `cross_aggregation/data/super_signals.json` | payload as `super_signals` | **consumed** |

Four of six are consumed. The two genuine candidates are **3,977 minutes** between them, not 56,952.

## What this changes about the corpus's own framing
The inventory's `COST_DEFECT` label and any "no consumer" claim must name **the output path and its reader**, not the
workflow slug. A slug absent from the payload is evidence of nothing: this repo routes data through at least three
layers (source_system names, the dashboard generator, and the resolver) and the same workflow can appear in one,
both, or neither.

## Rule this adds
*To prove a workflow has no consumer, follow its output file — never its name.* Grep the written path, count the
readers outside the writer, and check whether the reader is the payload builder. Three separate false positives in
one sitting is the cost of skipping that step.

## Re-verified status of the earlier dead-output finding
`2hour_challenge` still stands: its output `REAL_CHALLENGE_RESULTS.json` has **1 mention in the whole repo (the
writer)**, is **404 at every live URL**, and no builder reads it — that one survives all three trap classes.

Validations still pending: `e2e59c6995` (live page still `full ledger:` 0), `20f92d7bc03a` (copy-trader run still in
progress), `1374a925f9` (no `ai-model-portfolios-daily` run since the commit).
