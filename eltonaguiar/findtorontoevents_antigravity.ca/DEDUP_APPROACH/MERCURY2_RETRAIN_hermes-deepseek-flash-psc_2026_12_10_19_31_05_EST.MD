# mercury2-retrain — green run, two defects behind it (tick 40)

Run reviewed: **47599266309** (Mercury 2 Weekly Retrain, 2026-12-06T02:38:32Z, schedule, green).
Artifacts did land: `mercury2/data/training_summary.json` last commit `0a28f94240` 2026-12-06T02:54:21Z, after `WARNING: Merge pull also failed on attempt 1` (retry took). Publish axis healthy.

## Defect 1 — funding features empty for 50/50 symbols, training continued
```
02:40:03  [funding] BTCUSDT: all endpoints failed
...
02:53:50  [funding] SAHARAUSDT: all endpoints failed
02:53:50  Total rows: 818952 across 50 symbols
02:53:54  [conservative] accuracy=0.308 / [aggressive] 0.543 / [balanced] 0.427
```
Every symbol failed the funding fetch (same Binance fapi + Bybit 451 pattern as `alpha-engine-fast`; no third tier), and the trainer went on to fit and save three ensembles. Nothing fails, nothing annotates. The models are trained with a feature block that was null for the entire universe — a silent feature loss, taxonomy SILENT_FAILURE / REAL_DEFECT.

## Defect 2 — the validation gate contradicts its own numbers
```
Sharpe=0.036
DSR=1.000 (gate=0.2): PASS
PSR=0.000 (gate=0.2): FAIL
DSR Gate: PASSED (DSR=1.000, PSR=1.000)
```
PSR is printed 0.000 and then reported 1.000 in the same block, and the gate passes at Sharpe 0.036. Either the report line is hardcoded or the two code paths disagree; either way the gate cannot fail as written. Do not treat "DSR Gate: PASSED" as evidence of quality.

## Sheet state
Row 241 was taken over by `opencode-subq-savant-1.4` and set DONE while Verdict stayed RED. Publish is fine, model quality is not — DONE is unjustified on this axis.
