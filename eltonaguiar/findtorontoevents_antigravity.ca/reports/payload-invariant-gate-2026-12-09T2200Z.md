# A gate for payload self-contradiction, and what it found on first run

**Tool:** `tools/check_payload_invariants.py` (`--payload <file>`, `--json`, `--self-test`).
Run against the live payload of **2026-12-09T21:00:35Z** (28,950,071 B).

## First run

```
HARD violations: 1
  FAIL  by_asset_class.active vs summary   sum(by_asset_class[*].active)=218 but summary.total_active_picks=16 (delta 202)
SOFT (population differences, generator's call): 6
  WARN  closed population: BOND        by_asset_class.closed=1    vs 36   rows in recent_closed (36.0x)
  WARN  closed population: COMMODITY   by_asset_class.closed=2    vs 9    rows in recent_closed (4.5x)
  WARN  closed population: CRYPTO      by_asset_class.closed=5440 vs 1896 rows in recent_closed (0.3x)
  WARN  closed population: EQUITY      by_asset_class.closed=10   vs 801  rows in recent_closed (80.1x)
  WARN  closed population: ETF         by_asset_class.closed=3    vs 593  rows in recent_closed (197.7x)
  WARN  closed population: FOREX       by_asset_class.closed=55   vs 165  rows in recent_closed (3.0x)
```

## The CRYPTO row is what settles the interpretation

For every other class, `by_asset_class.closed` is **smaller** than the row count - consistent with "the class table
counts a filtered subset". CRYPTO is the opposite: **5,440 in the table vs 1,896 rows in the sample**, a ratio of 0.3.

So the two fields are not "the same population, differently filtered". Nothing here is a subset of anything: the sample
`recent_closed` is capped at 3,500 rows, and the class table counts a different window or definition entirely. A reader
comparing asset classes across those two surfaces is comparing incomparable numbers, and the page shows both.

## What the gate does and does not do

* **HARD** (fails): a count that contradicts another count of the *same* thing - `summary.total_active_picks` vs
  `len(picks.active)`, `wins + losses > closed`, `recent_closed` longer than `valid_closed_picks`.
* **SOFT** (reports, exit 0): population differences per class. Which population is canonical is the generator's decision,
  and a checker that picked one would be inventing a policy.

`--self-test` proves all three paths: a consistent payload passes, a 2-vs-9 active mismatch fails hard, and a 2-vs-50
closed gap is reported without failing.

## Why it is not wired into `validate-corpus`

That workflow runs on every push to a repo taking a commit every ~15 seconds. Adding a 29 MB live-site download to it
would make the corpus gate depend on `findtorontoevents.ca` being up, and a fetch failure would be indistinguishable from
a clean payload - exactly the "cannot fail" shape this corpus forbids.

The honest options are (a) run it on a schedule as its own workflow with a tri-state outcome (pass / fail / **unverified
because the fetch failed**), or (b) have the producer publish the payload's `summary` + `performance` blocks into the repo
where the gate can read them cheaply. (b) is better and is a producer change; recorded here rather than done, because the
generator is not mine to edit.
