# ETF picks were generated daily and never read — the "supply gap" is a wiring gap — 2026-12-09 (wakeup 33)

## Question this answers
*"For financial related workflows — where does the output go, does it feed findtorontoevents.ca/audit
or one of its data sources?"*

Of **151** financial/crypto/scanner workflows, traced by their committed output paths against the
**102** input paths `audit_trail/dashboard_generator.py` actually reads:

| outcome | count |
|---|---|
| writes a path the dashboard ingests | **47** |
| writes JSON the dashboard never reads | **70** |
| no explicit output path in the YAML | 34 |

The 70 are the "leave but come up with a modified approach" list. One of them was a live defect, not a
dead end.

## The defect
`alpha-engine-etf.yml` commits three files. Two are registered sources in the generator:

| file | registered | rows |
|---|---|---|
| `alpha_engine/data/etf_sector_picks.json` | yes, L4120 `etf_sector_rotation` | - |
| `alpha_engine/data/etf_decay_picks.json` | yes, L4116 `leveraged_etf_decay` | - |
| **`alpha_engine/data/active_picks_etf.json`** | **no - 0 occurrences** | **11** (`generated_at 2026-12-09T00:48:13Z`, e.g. `DBC`, `asset_class=ETF`) |

The one file with no reader is the one carrying the picks. ETF therefore renders empty on `/audit`
while a fresh, populated pick file sits in the repo.

The README's diagnosis is wrong on this point:

> *"ETF — Sparse upstream ... ETF hard ban removed (2026-04-19); visibility now limited mainly by lack
> of emitted rows + same non-crypto gates when rows exist."*

Supply is not the constraint here: **11 rows were emitted today**. There was no reader.

## The file already documented this exact failure
The BOND entry immediately below carries the precedent in its own comment:

> `# ... Workflow: .github/workflows/alpha-engine-bond.yml writes the JSON; this registry entry lets`
> `# dashboard_generator ingest it. Added 2026-05-12 per reports/asset_class_expansion_2026-05-12.md`
> `# (BOND n=18 sub-floor; wiring gap was blocking volume ramp).`

BOND had the same wiring gap, was fixed in May 2026, and its registry line was added. ETF's was not.
So this is not a novel hypothesis - it is a fix that was applied once and, one class over, never
applied.

## Landed
**`0bf82b50d70f08cf40cc92f1e1baa33d6c1165c8`** - one registry tuple, mirroring the BOND entry:

```python
    ("etf_strategies", "alpha_engine/data/active_picks_etf.json", None),
```

with a comment recording why. No class override needed: the picks carry `asset_class=ETF` themselves.
`py_compile` clean; tuple verified at L4127, directly above `bond_scanner`.

Validation dispatched: **run `48239164655`** (`audit-dashboard.yml`, head `5632a989`, which includes
the fix plus two peer commits). **Not yet verified**: whether `dashboard_data.json` now contains ETF
rows. That is the acceptance test for the next cycle - a registered source is not proof of ingested
rows.

## Process note worth keeping
The read-back after the PUT reported the fix **absent** - `raw.githubusercontent.com` served the
pre-patch blob (806,225 B) for a minute after the write. The contents API showed the truth (806,787 B,
tuple present). **Raw file reads are CDN-cached; verify writes through the contents API or the commit
object, never through a raw URL.**

## Secondary finding
`non_crypto_agent/data/etf_picks.json` is registered with an explicit class override of **`EQUITY`**
(L4183), not `ETF`. Either those picks are equities mislabelled as ETF upstream, or the override
mislabels ETF picks as EQUITY in every class rollup. Not investigated this cycle; flagged because it
sits two lines from the fix and affects the same class subtotals.
