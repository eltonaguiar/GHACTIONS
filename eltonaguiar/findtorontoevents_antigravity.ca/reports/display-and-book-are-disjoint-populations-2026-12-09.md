# The display and the book are almost disjoint populations — 2026-12-09 (wakeup 133)

Payload `2026-12-09T11:33:23Z`. I joined the active pool to the resolved book **by source**, which is the join the
page never shows. The two populations barely overlap.

## Measured
| quantity | value |
|---|---|
| distinct `source_system` in `active_raw` | **85** |
| distinct `source_system` in `recent_closed` | **19** |
| sources present in both | **18** |
| active rows from a source **with** closed history | **910 / 4,960 = 18.3 %** |
| active rows from a source **with no closed history at all** | **4,050 / 4,960 = 81.7 %** |

**81.7 % of what the page can show cannot be graded from the book at all** — those 4,050 rows belong to 67 sources that
have never resolved a single pick in the published 3,500-row window. The largest of them, `inverse_mutations`, is
**2,487 rows — half the pool** — with **zero** closed rows under either spelling.

## And the inversion
The closed book is dominated by two sources that the display barely uses:

| source | active rows | closed rows |
|---|---|---|
| `kimi_riseoftheclaw` | **61** | **1,793** |
| `luxalgo_filters` | **16** | **1,186** |
| everything else combined | 4,883 | 521 |

Two sources produce **2,979 of 3,500 closed picks (85 %)** — and contribute **77 active rows (1.6 % of the pool)**. So
the emitters that decide the profit-and-loss almost never appear on the page, and the emitters that fill the page
almost never resolve.

## A label drift that breaks the join
`inverse_mutations` is not the producer's name for itself. `alpha_engine/inverse_loser_mutations.py:245` writes:

```python
inv["source_system"] = "inverse_loser_mutation"     # singular
```

while the payload carries the **plural**, assigned at ingest by two consumers:

```
audit_trail/dashboard_generator.py:4111   ("inverse_mutations", "alpha_engine/data/inverse_picks.json", None)
alpha_engine/feed_health_monitor.py:26    "inverse_mutations": "alpha_engine/data/inverse_picks.json",
```

and one consumer keys on the **singular**: `alpha_engine/auto_dna_mutator.py:393` →
`source == "inverse_loser_mutation"` (the mutation kill/promote loop). Nothing else in the repo uses the plural for a
producer. So a payload row labelled `inverse_mutations` cannot be traced back to the code that wrote it by name — which
is exactly how I lost it twice today before finding line 245.

## What this means, stated plainly
- *"Does the financial output reach `/audit`?"* Yes — 4,960 active rows and 3,500 closed.
- *"Can its value be established?"* For **18.3 %** of the displayed rows, yes. For 81.7 %, no: those sources have no
  resolved picks, so `pf`, `sharpe`, `n` and `wr` do not exist for them and cannot be computed from this payload.
- *"Is it a book?"* Only 18 sources resolve. Two decide the result. Neither is what the page displays.
- *"Should we scrape, keep or modify?"* The population split says the useful action is not pruning the display — it is
  **making the display's emitters resolve**: 67 sources emit and never close. A source that never resolves cannot
  contribute to a track record, and 50 % of the pool is one such source.

## Fixes this implies (none landed — each is a policy call)
1. **Emit the label the producer writes.** One string, chosen in one place: either rename the two consumer sites to
   `inverse_loser_mutation`, or change line 245 to the plural. The rename touches the payload label, so it needs a
   decision about downstream filters.
2. **Require resolution before display.** A source with zero closed picks could be shown as *shadow* (present, marked
   ungraded) rather than mixed into a pool that reads as recommendations. The gate machinery
   (`passes_active_gate`) already has a shadow concept for TOD/confidence.
3. **Report the join on the page.** "18.3 % of displayed rows come from sources with a resolved history" is one line and
   it is the single most informative number about the dashboard's evidentiary basis.

## Validations still owed
`0b8386b0e7` (gainer) — run `48300733413` started 12:21:28 and was still in the scoring step at 12:24; its
`Validate proof-protocol metadata` step had not run yet. `e2e59c6995` still waits for a build that starts after 11:17;
the in-flight `audit-dashboard` run began at 10:51 and is now past its 145-minute job window at ~13:16Z.

## Rule this adds
*Join the pool to the book by source before describing a dashboard as a track record.* An active pool can be 4.5×
wider than the resolved book (85 vs 19), and when it is, most of what is shown is ungradable — the display and the
evidence are different populations, not different views of one.
