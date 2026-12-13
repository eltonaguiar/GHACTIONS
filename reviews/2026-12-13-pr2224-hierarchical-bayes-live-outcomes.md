# PR #2224 — hierarchical-bayes now fits strategies that have live per-symbol outcomes (#2216)

**Verdict:** MERGED as `1c4f14a6fbfaa5630b0ed11a9e7e0d955ada5d1e` at 2026-12-13T18:05:31Z, after a
green dispatch run on the branch. PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2224

## Defect (measured, not inferred)

`Hierarchical Bayesian Edge Update` (daily 02:19 UTC) had a green badge and fitted nothing. Three
independent impossibilities, read directly from `ejaguiar1_stocks`:

1. `strategy_test_runs`: `COUNT(*)=51`, `MIN/MAX(created_at)` = 2026-04-03 00:25:22 → 00:25:42,
   `SUM(symbol IS NULL)=51`. The consumer filter `symbol IS NOT NULL AND trades >= 20` → 0 rows.
2. Only writers in-repo are `scripts/sync_backtests_to_mysql.py` / `scripts/sync_winners_to_mysql.py`:
   `symbol` is absent from both INSERT column lists, and neither is referenced by any workflow
   (`git grep` over `.github/workflows` = 0 hits).
3. The four hard-coded strategy ids (`ema_crossover`, `bollinger_bounce`, `crypto_momentum_trend`,
   `rsi_mean_reversion`) have **0 rows** in `at_pick_outcomes` (66,100) and **0** in `trading_picks`
   (165,272), prefix match included.

## Fix

- `alpha_engine/validation/hierarchical_sharpe.py`: `load_returns_from_pick_outcomes()` (per-symbol
  `COUNT`, `AVG(pnl_pct)`, `VAR_POP(pnl_pct)`; status WON/LOST; ≥20 resolved; 120d), `--source
  auto|test_runs|pick_outcomes`, `--out-json`, diagnostics for both sources.
- `alpha_engine/validation/live_strategies.py` (new): prints strategies with ≥2 symbols × ≥20 resolved
  picks in 120d (`unknown` excluded), exit 1 when none.
- `.github/workflows/hierarchical-bayes.yml`: discover (limit 6) instead of a literal list, fit with
  `--source pick_outcomes`, upload `bayes_out/` as artifact `hierarchical-bayes-posteriors`.
- Second latent defect exposed by the first dispatch: `write_results_to_db()` UPDATE'd
  `deflated_sharpe`/`prob_sharpe`, which do not exist on the live table → MySQL `1054 (42S22)` on every
  strategy, scored as a failed fit (`Strategies with a fitted model: 0/4`). Now metadata-only,
  opt-in `--write-db`, skipped with a logged reason when no per-symbol row exists.

## Verification (run ids + verbatim lines)

First dispatch, run `49143720931` (branch `e931b9a0`) — **failure**, and it is the evidence that the
fit path works and the write path was broken:

```
2026-12-13T17:59:47.0541631Z --- strategies with live outcomes ---
2026-12-13T17:59:59.6534755Z Fitting hierarchical model across 16 assets...
2026-12-13T18:00:02.0191352Z Sampling 2 chains for 2_000 tune and 3_000 draw iterations (4_000 + 6_000 draws total) took 2 seconds.
2026-12-13T18:00:02.6491282Z mysql.connector.errors.ProgrammingError: 1054 (42S22): Unknown column 'deflated_sharpe' in 'field list'
2026-12-13T18:00:21.6085157Z Strategies with a fitted model: 0/4
```

Second dispatch, run `49144227197` (branch `6b9b916d`) — **success**, artifact ID 16689325478, 3939 B:

```
2026-12-13T18:04:08.1076880Z   at_pick_outcomes: 16 usable asset(s) (>= 20 resolved picks per symbol, 120d)
2026-12-13T18:04:10.1292996Z Passing P(Sharpe > 0.0) >= 0.95: 4/16
2026-12-13T18:04:41.3352273Z Strategies with a fitted model: 6/6
2026-12-13T18:04:42.3504815Z Artifact hierarchical-bayes-posteriors has been successfully uploaded! Final size is 3939 bytes.
```

Gate results at merge time: luxalgo_confluence 4/16, st_fear_greed_contrarian (Revival) 4/9,
claude_ml_moderate_mut 0/18, Crypto RSI Scout 0/4, battleground_ml_relaxed_mut 0/12,
battleground_vwap_1h_mut 0/12.

Local (Python 3.11.15 venv, pymc 5.28.5 / arviz 0.23.4 / pandas 3.1.2 / numpy 2.4.6): 300-draw
dry-run on luxalgo_confluence → 16 assets, JSON written; `--strategy-id ema_crossover --source
pick_outcomes` → rc 1 with `at_pick_outcomes rows for strategy='ema_crossover': 0`.
The opt-in UPDATE was exercised on the live table inside a rolled-back transaction: rowcount 1,
`metadata_json` = `{"hdi_lower": -0.11, "hdi_upper": 0.9, "prob_sharpe": 0.98,
"bayesian_model": "hierarchical_normal_means", "posterior_mean_sharpe": 0.4321}`, 0 rows left.

## Post-merge state

- `main` head = `1c4f14a6`; `alpha_engine/validation/live_strategies.py` present on main (3268 B).
- Issue #2216 auto-closed by the merge and commented with the measurements above.
- Follow-up filed as #2225: `strategy_test_runs` still has no producer that writes `symbol`, and the
  DDL drift (`deflated_sharpe`/`prob_sharpe` documented but absent live).
- Not yet observed: the first **scheduled** run on main (02:19 UTC) — that is the standing proof.

## Caveats recorded, not fixed

- `unknown` strategy bucket: 4,772 resolved picks with no strategy attribution (data hygiene).
- `prob_gt_target` is reported per asset but nothing consumes it; the promotion gate still reads
  `strategy_test_runs`, which is empty for these strategies.
- Posterior Sharpe is `mean(pnl_pct) / SE`; with n≈150 the magnitudes are large and negative for
  losing symbols — that is the model's stated semantics, unchanged by this PR.
