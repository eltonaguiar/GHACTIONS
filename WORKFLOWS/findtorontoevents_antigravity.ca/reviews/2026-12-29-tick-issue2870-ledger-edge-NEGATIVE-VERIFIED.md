# Issue #2870 (Statistical Rigor Validation): the 1000-signal bar is a symptom - the resolved ledger has a NEGATIVE edge

Date: 2026-12-29 · Unit: issue #2870 · Verdict: NEGATIVE EDGE, VERIFIED (no merge, no PR)

#2870 is pinned "ONLY CLOSE WHEN REAL CONDITION CLEARS: the Statistical Rigor Validation run is
green on its own merits (signal count and statistical checks pass) and the closed-picks
data loss/negative edge is fixed". This tick measured both halves of that condition.

## 1. The failing run (verbatim, from its own log)

Run `52420269631` · failure · schedule on `main` @ `212887e7a` · 2026-12-29T00:51:18Z
(`repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52420269631`; workflow
`.github/workflows/statistical_validation.yml`, id 282205733):

```
2026-12-29T01:36:57.6369169Z ##[error]only 501 signals, need 1000 (pass --min-signals to lower, not recommended)
2026-12-29T01:36:57.6375052Z Loaded 501 closed trades with pnl_pct from alpha_engine/data/closed_picks.json
```

## 2. 501 is not the size of the closed-trade history - it is a churning working set

`alpha_engine/data/closed_picks.json` on `main` (`cda409f81`): 501 records, 501 distinct
`dedup_key`, all 501 with a numeric `pnl_pct`, 677,280 bytes.

The same file at earlier commits (raw contents fetched per ref, then counted with `json.load`):

| ref | when | records |
|---|---|---|
| `b9fd9f9ba` | 2026-09-30 20:57 | 512 |
| `472faf4f8` | 2026-09-30 23:00 | 2,113 |
| `b357849ea` | 2026-11-30 23:53 | 2,226 |
| `cda409f81` | 2026-12-29 (main) | 501 |

Blob size over December: 2,224,671 B (2026-12-04) → 1,486,315 B (12-14) → 1,042,247 B (12-23)
→ 373,298 B (12-26) → 677,280 B (12-29). The file is rewritten dozens of times a day (100
commits touched it in the four days to 2026-12-29) by both the alpha engine and the outcome
resolver, and its count goes down as well as up. A validator that reads only this file is
sampling a rolling window, not the ledger.

The archive is not the missing history either: `alpha_engine/data/expired_picks_archive.json`
on `main` is 31,032 entries - status `OPEN` 27,485, `ACTIVE` 3,517, no status 30 - with only
344 carrying `pnl_pct` and ZERO `dedup_key` overlap with `closed_picks.json`. It stores
expired/unsold picks, not resolved outcomes.

## 3. The resolved ledger really does have >1000 signals - in MySQL

`ejaguiar1_stocks` @ mysql.50webs.com, table `at_raw_picks` (the table the outcome-resolver
workflow writes):

- rows by status: `LOST` 38,629 · `WON` 36,353 · `CLOSED` 30,515 · `ABANDONED` 27,617 ·
  `EXPIRED` 11,304 · `OPEN` 2,225 (138,643 total).
- rows carrying `pnl_pct`: 117,667 (117,639 of them within ±100%).
- `at_signal_outcomes`: 54,212 rows.

`pnl_pct` there is PERCENT, verified against entry/exit prices on 8/8 sampled rows, e.g.
`HG=F LONG 6.26499987 -> 6.48050022` stored `3.4398` vs computed `3.440`; `WIFUSDT SHORT
0.1701 -> 0.1608` stored `5.4674` vs computed `5.467`.

## 4. With the real sample, the statistical checks FAIL on merits

Ran the repo's own `statistical_validator.py` (from `main`, with `alpha_engine/pnl_units.py`)
on the MySQL ledger, converted to fractions, ±100% sanity filter, all terminal statuses
(`WON/LOST/CLOSED/EXPIRED/ABANDONED`):

| input | n | Sharpe | MC percentile | bootstrap 95% CI | PSR | checks |
|---|---|---|---|---|---|---|
| closed_picks.json (main) | 501 | -3.272 | 0.0% | [-5.195, -1.725] | 8.9e-05 | 0/4 |
| MySQL ledger, first 5,000 | 5,000 | -0.540 | 0.7% | [-0.957, -0.106] | 0.007 | 0/4 |
| MySQL ledger, all | 117,639 | -0.198 | 0.0% | [-0.288, -0.109] | 0.000 | 0/4 |

`Validated: False` in all three. 235x more trades does not move the PSR toward 0.95 - the
mean return of the resolved ledger is negative, so the null-test percentile is at the bottom
of its distribution.

## Verdict

- The `only 501 signals` error is a symptom of validating a working-set JSON, not the cause
  of the red. The signal-count half of #2870's condition is trivially satisfiable by reading
  `at_raw_picks` (117,639 measurable trades) or `at_signal_outcomes` (54,212).
- The statistical half is NOT satisfiable by volume: the resolved ledger is a net loser
  (Sharpe -0.198, PSR 0.000, CI entirely below zero). #2870 must stay open until the edge is
  positive, and `--min-signals` must not be lowered (lowering it would only turn the run
  green while hiding a negative edge).

## Caveats / what was not done

- The ±100% filter drops 28 MySQL rows; `ABANDONED` rows are included as terminal.
- No `meta.json` verdict change, no validator code change, no PR opened, no workflow touched.
  The fix direction (read the MySQL ledger instead of the 501-row file) is a design change
  that needs an owner decision on which ledger is canonical.
