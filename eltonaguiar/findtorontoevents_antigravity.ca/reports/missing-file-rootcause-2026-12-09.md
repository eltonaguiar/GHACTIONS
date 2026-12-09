# missing_file class: 122 hits on active_picks.json, root-caused - 2026-12-09

`active_picks.json` accounts for 122 of the missing_file markers, concentrated in three workflows:
`cross-aggregator` 54, `alpha-engine-live` 12, `audit-impact-tracker` 1. Four distinct causes, only one of them
still live.

## 1. Already fixed - the ml_battleground and paper_trading reads are commented out

`cross_aggregation/aggregator.py` no longer reads those paths:

```
112|  # "ml_bg_a":  "ml_battleground/system_a_filter/data/active_picks.json"
113|  # "ml_bg_b":  "ml_battleground/system_b_regime/data/active_picks.json"
125|  # "ml_bg_d":  "ml_battleground/system_d_carry/data/active_picks.json"
136|  # "paper_trading": "paper_trading/data/active_picks.json"
```

That is the right call: `ml_battleground/system_a_filter/scanner.py` writes `active_picks` **inside
`dashboard.json`** (lines 744-760), never a standalone `data/active_picks.json`. The path could only ever 404. The
54 markers are historical.

## 2. Still live - `.gitignore` blocks three paths the aggregator DOES read

Measured with real probe files, not by reading pattern order:

| path | git verdict |
|---|---|
| `mercury2/data/active_picks.json` | tracked, present |
| `battleground/data/active_picks.json` | tracked, present |
| `coinglass_strategies/data/active_picks.json` | tracked, present |
| `ml_battleground/system_a_filter/data/active_picks.json` | **ignored** (`!!` on `.gitignore:326 **/data/active_picks.json`) |
| `paper_trading/data/active_picks.json` | **ignored** (same rule) |
| `breakout_arena/approach_a_sr_breakout/data/active_picks.json` | **untracked but committable** (`??`) |

`.gitignore` has an un-ignore list (lines 337-353) but `ml_battleground/system_a..e` and `paper_trading` are not on
it. Any producer writing there is silently excluded from every commit.

## 3. Still live - the breakout scanners cannot report failure

`breakout-arena.yml` runs three scanners, each self-silencing:

```
python -m breakout_arena.approach_a_sr_breakout.scanner 2>&1 || echo "Approach A failed"
python -m breakout_arena.approach_b_ml_breakout.scanner  2>&1 || echo "Approach B failed"
python -m breakout_arena.approach_c_spike_reverse.scanner 2>&1 || echo "Approach C failed"
```

In the retained logs: Approach A prints `Loaded state: 0 active, 0 closed` then `Active picks: 0` on every run,
and Approaches B and C print **nothing at all** - no output, and no `Approach X failed` line either. A crash is
therefore indistinguishable from "no signals today", and the run stays green. `active_picks.json` never reaches
the repo, which is consistent with the file being absent while `closed_picks.json` and `dashboard.json` from an
older run are committed.

## 4. Consequence in the aggregator

Its three live breakout inputs are empty, so `cross-aggregator` logs `Could not load ...breakout_arena/...` once per
approach per run and aggregates from the three inputs that do load (`mercury2`, `battleground`, `coinglass`). The warnings
are accurate; the pipeline above them is not producing.

## Fix order

1. Drop `|| echo "Approach X failed"` from the three scanner steps so a crash fails the job. This is the one-line
   change that turns four months of silent emptiness into a red run. Ask B and C why they print nothing.
2. If `ml_battleground/system_*` or `paper_trading` are ever read again, un-ignore their paths in `.gitignore` in
   the same commit that re-enables the read. Do not re-enable the read alone.
3. Leave the commented-out paths commented out until the producers actually write standalone `active_picks.json`.

