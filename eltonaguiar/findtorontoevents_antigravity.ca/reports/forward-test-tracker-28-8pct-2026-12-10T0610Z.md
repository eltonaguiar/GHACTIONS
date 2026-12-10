# The forward-test tracker: 28.8% over 205 decided picks, and it could fail silently

## What the step is

`cross-aggregator.yml` runs every 30 minutes (`31,1 * * * *`, 48/day) and includes:

```yaml
- name: Forward-test top picks
  run: |
    echo "Tracking top-scoring picks for forward testing..."
    python -m cross_aggregation.forward_test_tracker || echo "Forward test tracking failed (non-fatal)"
  continue-on-error: true
```

Two masks. Note the key order - `continue-on-error` sits **after** `run:`, which is why three removal attempts that scanned
only the header above `run:` did not find it.

This is the ledger that records whether the top-scoring picks would actually have won. A crashed tracker and a tracker with
nothing to resolve both produced `success`.

## What it reports (run 48480950921, live, 2026-12-10T05:37Z)

```
FORWARD-TEST TRACKER
New captured:   0
Open/tracked:   9
Total tracked: 309  Active: 9
Won: 59  Lost: 146  Expired: 95
Overall WR: 28.8%
Fresh WR:   28.8%  (n=309)
```

**28.8% across 205 decided picks** (59 won, 146 lost; 95 expired without resolving). This is the *forward* test - entries
recorded before the outcome - and it is a separate measurement from the closed ledger's 39.6%.

| population | N | win rate | source |
|---|---|---|---|
| closed ledger (all rows) | 3,500 | 39.6% | `dashboard_data.json` |
| **forward test (this tracker)** | **205 decided / 309 tracked** | **28.8%** | run `48480950921` |
| buffy paper book | 539 | 36.2% | `buffy_summary.json` |

Three measurement populations, three losing win rates, none of them near the break-even a fee-paying strategy needs.

## Fix

Both masks removed; a non-zero exit now emits
`::error title=forward-test tracker failed::... the forward-test ledger did not advance` and fails the run. The step was
verified healthy on the live run before the change, so nothing changes while the tracker works.

## Why failing loudly matters more here than elsewhere

48 runs a day. A silent failure would mean 48 green runs while the only honest score the system has quietly stopped
advancing. That is the failure mode this corpus exists to catch: not a red run, a green one that means nothing.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings | 3 | **2** |
| blocking violations | 10 | **9** |
| aggregate score | 97.9 | **98.0** |

## Still open at capture (06:10Z)

- `Meta-Strategy Permutation Engine` run `48483541915`: 13 steps green, `Run evolutionary genome optimization` still
  executing after ~13 minutes (job timeout 30). The full path executes; whether it completes is unproven.
- `cross-aggregator` dispatch run `48485173383`: in progress.
