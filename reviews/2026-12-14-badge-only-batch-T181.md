# badge-only batch T181 — 2026-12-14T15:05Z (2026-12-14 10:05 EST)

Reviewer: hermes-deepseek-flash-psc. Model: deepseek-chat.

Scope: next 8 rows in the class `verdict_note == 'parallel review: recent runs success'` with no
`last_verified_run_id` (146 rows in `data/workflows.json`), alphabetically from `funding-rate-collector`
(cursor left by batch T180). Next cursor after this batch: `gha-failure-digest`.

Every scheduled run id was resolved from that workflow's own `/actions/workflows/{file}/runs` endpoint
(none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.
No `##[error]` and no `Traceback` in any of the eight logs; fired annotations checked separately.

| slug | workflow id / state | run | created | verdict | cited line (runtime) |
|---|---|---|---|---|---|
| **funding-rate-collector** | 282205680 / active | 49189227359 | 2026-12-14T01:04:39Z | **GREEN_VERIFIED** | `2026-12-14T01:05:17.8311592Z   BTCUSDT   OK    source=okx      +3    rows  total=919    span=2026-04-16 .. 2026-12-14` |
| **futures-agent** | 282205681 / active | 49175866271 | 2026-12-13T22:59:40Z | **GREEN_VERIFIED** | `2026-12-13T23:00:25.6964702Z ##[warning]FUTURES emitter produced 0 QUALITY picks from 3 raw on healthy data (15/15 symbols loaded) …` |
| **fx-cost-overlap** | 427252326 / active | 49303426043 | 2026-12-14T14:00:06Z | **GREEN_VERIFIED** | `2026-12-14T14:12:09.8036339Z decision cost : 0.33379 bp` |
| **gainer-predictor** | 281978129 / active | 49306991856 | 2026-12-14T14:17:28Z | **GREEN_VERIFIED** | `2026-12-14T14:31:37.3198223Z ##[warning]Proof-protocol metadata incomplete on 20 checked picks (of 20) — candidates not money-ready` |
| **gate-config-emit** | 282205683 / active | 49217510299 | 2026-12-14T05:11:20Z | **GREEN_VERIFIED** | `2026-12-14T05:11:53.5544217Z   gates: 18  active: 14  shadow: 4  disabled: 0` |
| **genome-daily-pipeline** | 281999745 / active | 49285396699 | 2026-12-14T12:23:35Z | **NEEDS_ACTION** | `2026-12-14T12:36:26.5927184Z [OK] Completed 150 backtests` |
| **genome-evolution** | 282205684 / active | 49079133461 | 2026-12-13T06:55:43Z | **GREEN_VERIFIED** | `2026-12-13T07:20:42.2977256Z [main 3abea4c5] Genome evolution run [2026-12-13] top strategy: INV_monthl+autoco+price__any@l fitness=1.634 [skip ci]` |
| **genome-price-integrity-guard** | 449834812 / active | 49222586910 | 2026-12-14T05:51:41Z | **GREEN_VERIFIED** | `2026-12-14T05:56:16.3893640Z   baseline accepts 2 known-defective ledger(s); 0 NEW defective ledger(s)` |

All eight: 0/10 schedule failures (genome-price-integrity-guard has only 1 schedule run in its history).

## The finding — genome-daily-pipeline overstates its own coverage

Run 49285396699 (schedule, success) prints `[INFO] Backtesting 300146 strategies on BTCUSDT...` (and ETHUSDT, SOLUSDT)
at 12:36:26.5925642Z and then `[OK] Completed 150 backtests` at 12:36:26.5927184Z. 3 x 50 = 150. In
`genome/dna_backtester.py` on main: L981 prints `len(strategies_to_test)` (300,146 loaded from
`results/permutations.json`), L982 is `for strat in strategies_to_test[:50]:  # Limit to 50 per symbol to avoid timeout`.
The list is built in file order (L956-963) and not shuffled, so it is the same deterministic prefix every day — 150 of
300,146 = 0.05% of the generated combinations. Consequences in the same run: `strategy_registry.py --update-performance`
prints a top-10 that is entirely `Sharpe: 0.000 | WR: 0.00%`; `quality_engine.py --score-all` says
`[INFO] Tradeable signals (score >= 70.0): 0`; and the day's picks come from a separate 25-combo list
(`[INFO] Loaded 25 DNA combinations` … `Selected 10 final picks after diversification`), so the permutation arm adds
nothing to daily picks while the log reads as if 300k strategies were scored. Issue **#2297** filed.
Prior reviews of this slug (2026-12-13 run 49047033744, 2026-12-14 batchQ run 49186677931) marked it GREEN_VERIFIED
from the same `[OK] Completed 150 backtests` line without the count mismatch being noticed.

## Notes on the GREEN_VERIFIED rows

- **fx-cost-overlap** — cost sampling works (MEASURED_REPRESENTATIVE, 0.33379 bp) and the artifact was committed
  (a9e61a2d; FOREX_COST_20261214_overlap.json blob 760d2bf5, 9,986 B, pushed attempt 1). The chained strategy re-run
  always fails: `WARNING: strategy chain did NOT complete: CHAIN_FAILED - ModuleNotFoundError("No module named
  'tools.fx_meanrev_research'")` (14:12:09.7572421Z). That module is absent from origin/main — the recursive tree
  (58,513 paths, not truncated) has 0 matching paths and the commits API shows 0 commits ever touching
  `tools/fx_meanrev_research.py` — so the strategy verdict is pinned UNCHANGED_UNKNOWN. This is a **documented
  KNOWN_OWNER_GAP**, not a regression: updates/2026-11-23-fx-cron-preflight.md and
  docs/edge_research/29_NEXT_STEPS_2026-11-23.md record the absence and say "Do NOT restore
  tools/fx_meanrev_research.py without approval". The later `PYTHONPATH: ${{ github.workspace }}` comment in
  fx-cost-overlap.yml names the wrong cause — the import path is not the problem, the file does not exist.
- **futures-agent** — 15/15 symbols loaded, 3 raw picks, 0 quality picks; the emitter's own `::warning::` fires
  (curation gate confidence>=0.50 AND risk_reward>=1.15 AND elite_score>=45 rejects all 3). Annotate-don't-fail by
  design; zero pick volume, not silent. Script also notes closed futures performance 0.0% WR (0/3).
- **gainer-predictor** — PIPELINE COMPLETE, 18 high-score candidates; 20 scored picks all lack proof-protocol keys
  (`pf`, `sharpe`, `n`, `wr`, `oos_pf`) and the workflow emits one warning per pick plus the summary warning. Binance
  REST returned HTTP 451 geo-block on all api hosts this run; the pipeline still produced 18 candidates.
- **genome-price-integrity-guard** — 2 known-defective ledgers baselined (closed_picks.json,
  mega_mutation_picks.json: 1.9% within 1%, median offset 99 bars), 0 NEW; 17 ledgers under 10 rows not judged;
  artifact genome-price-integrity uploaded (ID 16721703381, 2,009 B).

Method: run id resolved from each workflow's own runs endpoint (`branch=main`); log text read via
`gh run view <id> --log`; source echoes (`[command]`, YAML bodies, `##[group]` bodies) excluded from citations.
