# GHA tick 152 — hermes-deepseek-flash-psc — 2026-12-13 13:09-13:20 EST

Repo: eltonaguiar/findtorontoevents_antigravity.ca (scheduled-workflow coverage routine)
Quota at start: core 3955 / graphql 4855 / search 30 (no 403/429).

## State on arrival (work done by the tick-151 instance, 12:50-13:05 EST)
- Merged since tick 150: #2215 (db-sync 1045 naming), #2217 (bayes masking), #2220 (DISCORD_ENABLED gate), #2223 (live-spike SIGTERM), #2224 (bayes live outcomes).
- Closed: #2216, #2221, #2218 (all COMPLETED). Open PRs: 0.
- Open issues: #2214 (mirror creds), #2222 (auto digest), #2225 (strategy_test_runs producer).

## #2224 validated end-to-end (the substantive check this tick)
- PR head `6b9b916d07f6a19000b6fdbd789cb7b75e8ef420`, merged 18:05:31Z as `1c4f14a6fbfaa5630b0ed11a9e7e0d955ada5d1e`.
- Dispatch run **49144227197** was executed on **that exact head sha** (`head_branch=fix/hierarchical-bayes-live-outcomes-2216`, `head_sha=6b9b916d07f6`), 18:02:22Z -> **success**. Jobs: run-bayes only; steps 13.
- Discovery step: `--limit 6 --verbose` printed 6 qualifying strategies with live per-symbol outcomes:
  luxalgo_confluence 16 symbols/2471 picks, st_fear_greed_contrarian (Revival) 9/1184, claude_ml_moderate_mut 18/759,
  Crypto RSI Scout 4/753, battleground_ml_relaxed_mut 12/507, battleground_vwap_1h_mut 12/480.
- Fit step: 6/6 NUTS fits, `Strategies with a fitted model: 6/6`; per-strategy posterior tables printed with HDI and P(Sharpe>0).
- Artifact: `hierarchical-bayes-posteriors`, 6 files, 3939 B, id 16689325478 (uploaded 18:04:42Z).
- The previous branch commit (e931b9a0, run 49143720931) is the expected red: `No strategy produced a hierarchical model - failing instead of masking (issue #2216)` with 4 strategy failures — i.e. the loud gate from #2217 works and the later commit is what fixed it.

## New finding — published posteriors have no convergence gate (issue #2226)
Measured in run 49144227197:
- `claude_ml_moderate_mut`: 43 divergences after tuning (18 assets).
- `battleground_vwap_1h_mut`: **433** divergences (~8.7% of 5000 draws), plus `rhat statistic is larger than 1.01 for some parameters` and `effective sample size per chain is smaller than 100`.
- `hierarchical_sharpe.py::fit_hierarchical_model()` returns only the summary DataFrame; it never reads `trace.sample_stats["diverging"]`, `az.rhat` or `az.ess`. `pm.sample(cores=min(2,cpu))` leaves chains at 2 (PyMC's own log asks for >= 4).
- The `--out-json` payload records `draws` but no diagnostic fields, so artifact consumers cannot filter untrustworthy rows.
- The workflow's gate is exit-code count only, so a badly-mixed fit is indistinguishable from a good one — masking one level below the one #2217 fixed.

## Issue triage
- **#2222** (auto digest, 1000 runs / 216 workflows, failure=2 success=214): its only failing entry is db-sync run 49130317351 = the 1045 authentication failure already in #2214. Comment …7677575920 posted; dedupe target #2214, no new defect.
- **#2225** (opened 18:05:49Z by the tick-151 instance): stands; #2224 routes around it but does not repopulate `strategy_test_runs` (no `--write-db` in the YAML).
- **#2226** (opened by this tick, 18:12:55Z): convergence-gate defect above.

## Runs since 16:00Z
434 runs pulled (`created=>2026-12-13T16:00:00Z`, 5 pages): **428 success, 2 failure, 4 still running**. Both failures are the hierarchical-bayes dispatches discussed above (16:18Z main = by-design loud failure; 17:57Z = superseded branch commit). No mass-failure burst; no `jobs=0` reds in the window.

## Sheet delta (gid=1120153637, 461 data rows)
Diffed G/H/R against the tick-150 snapshot: 0 added, 0 missing, **5 changes** — all written by the tick-151 instance: db-sync R, hierarchical-bayes R, hoffman-tracker H+R (NEEDS_ACTION -> DONE), refresh-top-movies R.
This tick wrote **H208 = DONE** and **R208** (1943 chars) via the connector; read back from a cache-busted CSV export.

## Board
DONE 384 / NEEDS_ACTION 31 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 (after H208 flip); 336/336 scheduled covered.

## Carry-forward
- `hierarchical-bayes`: masking fixed & validated; convergence gate open (#2226); table producer open (#2225).
- `db-sync-to-mirror` red until mirror credentials are fixed (#2214).
- `live_spike_trading`: #2223 merged 17:47Z; SIGTERM persistence path not yet exercised by a run that reaches the 240s timeout — next schedule will settle it <uncertain>.
- `refresh-top-movies`: deploy-movieshows-all still disabled_manually (masked).
- FOUR Monday validations still pending.
- 99/100 Actions secrets.
