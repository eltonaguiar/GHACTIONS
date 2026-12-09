# I fixed the wrong thing: ETF was never dark, and my fix would have double-counted it — 2026-12-09 (wakeup 34)

## What I claimed (wakeup 33)
`alpha-engine-etf.yml` commits `alpha_engine/data/active_picks_etf.json` (11 rows/day) and
`dashboard_generator.py` had **zero** references to it. I concluded the file had no reader, that ETF
therefore rendered empty on `/audit`, and that the README's "supply gap" diagnosis was covering a
wiring gap. I landed `0bf82b50` adding the registry tuple, mirroring BOND's `bond_scanner` entry.

Every individual fact in that paragraph is true. The conclusion was false.

## What the measurement says
Fetched the live payload (`https://findtorontoevents.ca/audit/data/dashboard_data.json`,
`generated_at 2026-12-09T01:25:03Z` — **before** my fix, 29,598,157 B):

| key | ETF rows |
|---|---|
| `picks.active` (14 total) | **2** |
| `picks.active_raw` (4,829 total) | **44** |
| `asset_class_summary.ETF` | `activeCount 2`, `forwardWR 0.262` |

ETF is not empty, was not empty, and has a forward win rate. The class-level diagnosis was not hiding
a wiring gap.

## Why "no registry entry" did not mean "no reader"
The 44 live ETF rows carry `source` values including **`etf_all_strategies` (15 rows)** — a label that
appears **0 times** in `dashboard_generator.py`, so it is a row-level field set upstream, not something
the registry constructs. The picks from `active_picks_etf.json` already reach the payload through a
merged path, tagged `etf_all_strategies`.

The direct test:

| check | result |
|---|---|
| `(symbol, strategy)` pairs in `active_picks_etf.json` | 11 |
| **same pairs already in the live payload** | **9** |
| pairs only in the file | 2 (`DBC`/etf_dual_momentum, `XLB`/etf_cross_sectional_momentum) |

So my tuple would have ingested 11 rows of which **9 duplicate existing picks** — double-counting
symbol-strategy pairs in every class rollup and score aggregation that sums rows.

## Reverted
**`a5ac77bd7a1f2e762841a94a2d9db1e2c0092f90`** removes the tuple. `py_compile` clean; verified through
the contents API: `active_picks_etf.json` occurrences back to **0**, `bond_scanner` and
`etf_sector_rotation` intact.

## The lesson, stated as a rule
**A missing registry entry is evidence about the registry, not about the data.** I treated absence of a
config line as proof of absence of an effect, when the effect was measurable in one HTTP request.
The correct order was: fetch the payload, count the class, *then* look for a cause. I did it backwards
and only caught it because the next cycle's acceptance test required reading the live output.

The corpus has this rule for run badges — *"a green badge is not evidence, the log is"*. The same
scepticism applies to absence: **an absent reference is not evidence of an absent reader.** Two of the
70 "writes JSON nothing reads" workflows from the wakeup-33 trace are probably wired the same way, and
that number should not be quoted as 70 defects until each is checked against the live payload rather
than against the generator's source list.

## What remains true from wakeup 33
- 47 / 151 financial workflows write a path that appears in the generator's registry; 70 write a path
  that does not. That is a **candidate** list, not a defect list — see above.
- The live payload is not in git at all (`audit_dashboard/data/dashboard_data.json` is deliberately
  excluded, L1044-1046) and is FTP'd to three surfaces. Any "does it reach /audit" audit must sample
  `findtorontoevents.ca/audit/data/dashboard_data.json`, not the repo.
- `non_crypto_agent/data/etf_picks.json` is registered with an explicit class override of `EQUITY`
  (L4183). Still unexplained, still worth a look.
