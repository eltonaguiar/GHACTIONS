# Data-commit volume: measured by commits, not by crons — and a correction to yesterday's claim

**When:** 2026-12-10 ~12:10Z · **Method:** local git only, no API calls

## Two method errors I made and fixed this cycle

**1. Workflow cadence is not commit cadence.** I first ranked data files by the cron frequency of the workflows that `git add`
them. That produced nonsense: `data/freshpicks_gate_state.json` looked like **183 commits/day**. Measured:

```
data/freshpicks_gate_state.json                    commits=1   today=1   size=5971
copy_trader_intel/.../polymarket_trader_profiles.json  commits=9   today=9   size=67907
signal_aggregator/data/master_picks_history.json   commits=0   today=0   (no such file on main)
```

One commit total. The `git add` runs every hour; the commit only happens when the bytes change. Rank by **commits**, always.

**2. "No readers" does not mean "dead file" — these are state files.** `alpha_engine-live`'s own workflow says it:

> `# Previous approach (git commit) caused repo bloat with ~24 data…`

On ephemeral GitHub runners, a state file **must** be committed or it is lost between runs. So a state file whose only reader is
its own writer is still load-bearing. What is legitimate to question is the **cadence** and the **size**, never the existence.

## The measured picture (commits today × current size)

283 concrete data paths are `git add`ed by workflows; 241 exist on `main`. Ranked:

| commits today | size | ≈ MB/day | file | code readers |
|---|---|---|---|---|
| 13 | 85.1 KB | 1.08 | `alpha_engine/data/active_picks.json` | **397** |
| 9 | 256.5 KB | 2.25 | `cross_aggregation/data/consensus_outcomes.json` | 7 |
| 9 | 66.3 KB | 0.58 | `copy_trader_intel/data/polymarket_trader_profiles.json` | 3 |
| 9 | 41.0 KB | 0.36 | `copy_trader_intel/data/polymarket_picks.json` | 6 |
| 6 | **783.4 KB** | **4.59** | `alpha_engine/data/portfolio_copytrader.json` | 8 |
| 6 | 292.6 KB | 1.71 | `alpha_engine/data/gainer_portfolio_state.json` | **1** (= its writer) |
| 6 | 129.2 KB | 0.76 | `regime_terminal/data/regime_state.json` | 13 |

`active_picks.json` is the one file that clearly **earns** its commits: 397 code readers, 85 KB, 13 commits.

The best remaining candidate is **`gainer_portfolio_state.json`** — 292.6 KB rewritten up to 6×/day, and the only code that
mentions it is `alpha_engine/gainer_capture_strategy.py`, which both writes and reads it. That is a legitimate state file, but
292 KB is large for a state that only one module ever loads, and its history is in git anyway (so the previous versions do not
need to be re-stored — only the current one matters).

## The correction that matters most

Yesterday's report on `prediction-quality-tracker` said the committed file had **0 readers** and called the output chain
**orphaned**. That was wrong, and I found it by reading the script instead of grepping for the filename:

```python
HISTORY_PATH = os.path.join(DATA_DIR, "prediction_quality_history.json")
MAX_HISTORY_ENTRIES = 720  # 30 days hourly
...
history_data = _load_json(HISTORY_PATH, {"history": []})     # line 496
history.append(entry)                                         # line 577
history_data["history"] = history[-MAX_HISTORY_ENTRIES:]      # lines 578-579
_save_json(HISTORY_PATH, history_data)                        # line 582
```

It reads its own history, appends one entry, and keeps a **720-entry ring buffer** — which is why the file is a stable ~692 KB.
The commits are required (ephemeral runners), and the size is bounded by design.

So the honest version of #2003 is narrower than what I published: reducing 24 → 4 commits/day lowers **commit volume 4×** at a
**fixed** file size, and it **coarsens the series 4×** — 720 entries at 6-hourly spans **180 days**, not the 30 the code comment
documents. Whether that is a good trade depends on whether the series feeds a dashboard (resolution matters) or exists for git
archaeology (volume matters). It is one line to revert, and the corpus row now says exactly this instead of the tidier claim.

## What this cycle did not do

No workflow was changed on the strength of the commit-volume table. Every candidate is a legitimate state file; choosing a
coarser cadence changes a data product, and the honest move is to publish the numbers and the trade-off rather than trim
someone's history on a guess.
