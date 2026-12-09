# The 50 MB hub is 28 MB of duplicated trades plus 15 MB of whitespace — 2026-12-09 (wakeup 69)

Context: run `48237612512` passed every gate at 07:04:51Z and then sat in `Commit updates` for 30+
minutes. I had been describing that as push contention. It is contention **with a payload that should
not be that size**, and now it can be measured.

## Where the 49.7 MB goes
Downloaded `docs/strategy_hub/strategies_hub.json` at `main` (49,697,546 B) and measured the parsed
structure:

| part | bytes | share |
|---|---|---|
| `strategies[].evidence.trades` | **29,760,415** | 60% |
| pretty-print whitespace (`indent=2`) | 15,457,690 | 31% |
| everything else in `strategies[]` | 612,779 | 1.2% |
| all other top-level keys combined | ~150,000 | 0.3% |

`evidence.trades` holds **106,785 individual trade records** — median **113 per strategy**, maximum
**13,135 on a single row**. A trade record is 12 fields (`symbol, side, signal_ts, entry_ts, entry_px,
exit_ts, exit_px, exit_reason, cost_bps_rt, gross_pct, net_pct, tier`), so the hub carries roughly
28 MB of raw fills.

## And those fills already exist twice, as sidecars
| file | size |
|---|---|
| `docs/strategy_hub/all_trades.json` | **46,353,008 B** |
| `docs/strategy_hub/trade_log.csv` | **24,633,774 B** |

`tools/strategy_hub.py` contains ~50 references to `evidence["trades"]` and writes the same records to
both sidecars (`write_all_trades` L5093, `write_trade_log`). So one set of fills is published three
times, and the largest copy sits inside the file that every 6-hour regen pushes into a branch whose tip
moves every 10 seconds.

## What I landed — `d7ab8998e940`
The **whitespace**, which is free to remove. Two dumps switched to compact:

```python
# L6759 hub
json.dumps(_json_finite(payload), separators=(",", ":"), allow_nan=False)
# L5149 all_trades
json.dumps(safe, separators=(",", ":"), allow_nan=False)
```

Expected effect, from the measurements above rather than an estimate: `strategies[]` goes 46.32 MB ->
30.86 MB, so the hub lands near **31 MB instead of 49.7 MB**, and `all_trades.json` near **31 MB
instead of 46.4 MB** — roughly **30 MB less per regen commit**, with zero semantic change.

**Consumer check, because a serialization change is only safe if nobody reads it as text:**
| reader | how it reads the hub |
|---|---|
| `check_hub_regenerated.py` | `json.load` ×2 |
| `panel_freshness_gate.py` | `json.load` ×2 |
| `hub_flaw_audit.py` | `json.load` ×2 (+ `read_text` ×2, which is the CSV path) |
| `anchor_prose_check.py` | neither — it checks prose, not the hub |
The audit page fetches and `JSON.parse`s. The remaining five `indent=2` dumps in `strategy_hub.py`
write small artefacts and were left alone.

Verified on readback: file parses with `ast.parse`, exactly 2 compact dumps present, 5 `indent=2`
remaining (unchanged), commit `d7ab8998e940` on `main`.

## The bigger half I did not touch
Removing `evidence.trades` from the hub would take it from **49.7 MB to about 1.5 MB** — a 97%
reduction, because the rest of the file is 0.6 MB of `strategies` plus 0.15 MB of headers. I did not do
it: `strategy_hub.py` reads `evidence["trades"]` in ~50 places to build the HTML, the leaderboard and the
sidecars, so deleting the field means rewiring the generator to read `all_trades.json` instead. That is a
design change to the most sensitive file in the repo, during a period when regens are already failing,
and it needs a validating run rather than a hopeful push.

**The sequence that would actually end the freeze:** compact first (landed), then drop the embedded
fills in favour of the sidecars, then the regen commit becomes ~2 MB and a 10-second commit cadence stops
mattering.

## Still open
`48237612512` is at **31.4 min in `Commit updates`** and the hub is still `76170434`
(2026-12-08T13:44:55Z, ~18 h). This run uses its own checkout, so `d7ab8998e940` cannot help it; the next
regen is the first that can benefit.
