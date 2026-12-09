# VALIDATED: the proof-protocol check now reads picks, not key names — run 48300733413

`0b8386b0e7` has been pending since wakeup 122. It closed at **12:36:49Z on run `48300733413`** (gainer-predictor,
schedule, sha `47f3e31c0`, conclusion **success**), and the log carried exactly the signature the fix predicted.

## Cited log lines (`scan > Validate proof-protocol metadata`)
```
2026-12-09T12:36:49.2257545Z ##[warning]Gainer pick 0 missing proof-protocol keys: ['pf', 'sharpe', 'n', 'wr', 'oos_pf']
2026-12-09T12:36:49.2265655Z ##[warning]Gainer pick 1 missing proof-protocol keys: ['pf', 'sharpe', 'n', 'wr', 'oos_pf']
   … pick 2 … pick 18 …
2026-12-09T12:36:49.2295936Z ##[warning]Gainer pick 19 missing proof-protocol keys: ['pf', 'sharpe', 'n', 'wr', 'oos_pf']
2026-12-09T12:36:49.2297925Z ##[warning]Proof-protocol metadata incomplete on 20 checked picks (of 20) — candidates not money-ready
```

## Before and after, on the same check
| | before `0b8386b0e7` | after `0b8386b0e7` |
|---|---|---|
| items inspected | **6** — the dict's key names (`generated_at`, `threshold`, `total_scanned`, `buy_signals`, `top`, `all_scores`) | **20** — the real `top` list |
| warnings emitted | 6 | **20** (one per pick) |
| keys reported | `'n'` **missing** at indices 1, 4, 5 — a substring artefact on key names | all five listed for **20/20** picks |
| summary line | `Proof-protocol metadata incomplete — candidates not money-ready` (no count) | `incomplete on 20 checked picks (of 20)` |

The old run's fingerprint is gone: no index now omits `'n'`, because the membership test is against a dict of pick
fields rather than against the characters of a key name.

## What the fix established
**All 20 of gainer-predictor's candidates carry none of `pf`, `sharpe`, `n`, `wr`, `oos_pf`.** That was already the
suspected truth; now it is measured on the real list, with a count in the summary and 20 named warnings. A pick that
has no sample size, no risk-adjusted return and no out-of-sample figure cannot be scored — only counted — which is the
same conclusion the class-level analysis reached from the other side.

## Status
- `0b8386b0e7` — **VALIDATED** (`48300733413`, step `Validate proof-protocol metadata` = success).
- This is the third validated fix this session, after the corpus verdict gate (`48297711870`) and, earlier, the
  dashboard deploy-gate work.

## Rule confirmed
*Measure the instrument before trusting its reading.* The check had been reporting since it was written, in the exact
format of a working validator, while inspecting zero picks. A validator's first duty is to state what it looked at —
`checked N of M` is what made this defect visible once it existed, and its absence is what let the old one survive.
