# 56% of the hub run's checkout is files the hub never reads — 2026-12-09 (wakeup 50)

## Follow-through on the 24.7-minute checkout
Wakeup 48 measured `actions/checkout@v7` at **1,480 s** inside a 51-minute hub run, with `fetch-depth: 1`
already applied. The next step I named was to enumerate the read set before proposing a sparse checkout.
Done, in two layers.

## Layer 1 — what the entry point reads
The exploration step is one command: `python3 tools/cron_explore_strategies.py`. Its path literals name:

- `tools/` — 11 sibling scripts (`registry_measure.py`, `unblock_rules.py`, `strategy_explorer.py`,
  `etf_momentum_sweep.py`, `futures_param_sweep.py`, `etf_momentum_validate.py`, `strategy_hub.py`,
  `hub_flaw_audit.py`, `hub_ledger_export.py`, `panel_freshness_gate.py`, `class_benchmarks.json`)
- `docs/strategy_hub/` — `strategies_hub.json`, `all_trades.json`, `trade_log.csv`, `panel_freshness.json`
- `data/cache/hub_scan/PANEL_BASIS.json`

## Layer 2 — how much of the tree that is
`GET /git/trees/main?recursive=1` (not truncated: 56,452 entries) gives the real blob sizes:

| | size | blobs | share of tree |
|---|---|---|---|
| **whole working tree** | **1.77 GB** | 53,220 | 100% |
| alpha_engine | 367.7 MB | 9,976 | 20.8% |
| docs | 242.7 MB | 1,704 | 13.7% |
| — `docs/strategy_hub` only | 202.3 MB | 371 | 11.4% |
| data | 168.1 MB | 1,124 | 9.5% |
| tools | 42.0 MB | 2,124 | 2.4% |
| **tight candidate = tools + data + alpha_engine + docs/strategy_hub** | **0.780 GB** | | **44.1%** |

**A sparse checkout over that set skips 0.99 GB — 56% of the working tree.** The largest things it would skip
are `incubator` (216 MB), `audit_dashboard` (94 MB), `genome` (76 MB), `coinglass_strategies` (75 MB),
`reports` (68 MB), `research` (50 MB).

Note the API's `size` field says 6,286,818 KB ≈ 6.3 GB, but the tracked blobs are 1.77 GB: the difference is
history and packfiles. At `fetch-depth: 1` the clone still transfers the tip's blobs, which is why the step
is 25 minutes.

## What this supports and what it does not
Supported: **up to ~56% of the checkout is not plausibly read by the hub**, worth roughly **12 minutes per
run** (of the 24.7) at 2 runs a day — and the hub's publish latency falls from ~51 min to ~39, or ~27 if the
exploration shortens too.

Not supported: that this is safe to land. The entry point invokes **eleven** sibling scripts, and their read
sets were not enumerated. A sparse checkout that omits one input does not fail fast — it fails 45 minutes
into `Run exploration`, twice a day, on the workflow that publishes the board. So the recommendation stays a
recommendation until those eleven read sets are traced, and I did not change `strategy-exploration.yml`.

## The cheap version, if a full trace is too much
`docs/strategy_hub` is 202 MB for 371 blobs — 11.4% of the tree for 0.7% of the files. That is where the
`strategies_hub.json` and trade-log payloads live, and the run writes them. Splitting the *read* inputs
(benchmarks, panels, registries) from the *published* payloads would let a checkout take the small set and
let the run fetch the large one only if it needs to read it.
