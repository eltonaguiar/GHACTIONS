# T281 - macd_rsi_m048 Shadow Generator - GREEN badge, DEAD pipeline (never emitted a pick)

Reviewer: hermes-deepseek-flash, 2026-12-19 19:28 EST. Run ids resolved from this workflow's OWN
runs endpoint (`gh run list --workflow .github/workflows/macd-rsi-m048-shadow-daily.yml`), never
reused from a neighbouring workflow. Every quoted line below is a RUNTIME line carrying a GHA
timestamp; source echoed into the log was rejected.

## Verdict

**GREEN_VERIFIED as a run, RED as a pipeline: the green is a silent no-op.**

The workflow ran to completion 11 consecutive days (2026-12-09 .. 2026-12-19) with `success`, and
in that time it generated **zero** would-be picks - not by market conditions, but because the
volume filter in the upstream strategy can never pass with the data the generator feeds it.

## Run adjudicated

| item | value |
|---|---|
| workflow | `.github/workflows/macd-rsi-m048-shadow-daily.yml` (macd_rsi_m048 Shadow Generator) |
| run id | **50553294804** (2026-12-19 23:22:47Z start, 80s, `success`) |
| `##[error]` count in full log | 0 |

Runtime evidence (verbatim):
- `2026-12-19T23:24:02.9769164Z [shadow] generated 0 would-be pick(s)`
- `2026-12-19T23:24:06.2912975Z ##[warning]path missing from the working tree, leaving origin's version: verified_strategies/paper_pilot/macd_rsi_m048_shadow_picks.jsonl`
- `2026-12-19T23:24:06.6580866Z origin/main already holds these file contents - nothing to push`

The "path missing" warning is the tell: the shadow JSONL **does not exist in the repo at all**
(confirmed against the `verified_strategies/paper_pilot/` directory listing on main - the file is
absent; every sibling pilot has its `*_paper_log.jsonl`). It has never been created, so the commit
step has never had anything to commit.

## Root cause (structural, provable from source)

`verified_strategies/paper_pilot/macd_rsi_m048_shadow_generator.py`, `_fetch_ohlc_as_df`:
```python
if "volume" not in df.columns:
    df["volume"] = 1_000_000.0
```
The Binance kline helper (`tools/ai_tournament/price_tracker.py::_fetch_ohlc_crypto_binance`)
returns OHLC only - no volume - so every bar gets the **same constant** volume.

`baby_strategies/proven_winners.py::MACDRSIMomentumStrategy.generate_signals` gates both entry
sides on a volume surge against a 20-bar mean:
```python
current_vol > current_vol_ma * self.volume_mult   # volume_mult = 1.1
```
With a constant volume series, `current_vol_ma == current_vol`, so `1.0 > 1.1` is **False on every
bar of every symbol, forever**. Both the LONG and the SHORT branch require it, so `generate_signals`
returns `[]` unconditionally. This is not a rare-signal artifact - it is arithmetic.

Corroborating state: `macd_rsi_m048_state.json` on main still has
`"last_update_utc": "2026-06-06T02:30:43.894777+00:00"` and `"day_count": 62` - `update_state()`
only runs when `picks` is non-empty, so the state file has not moved since the pilot was seeded
2026-06-05. The promotion gate this workflow exists to feed has therefore never received a single
forward observation.

## Blast radius

- All 11 green runs since 2026-12-09 are **silent no-ops**; the `success` badge on this workflow
  carries no information.
- The stated purpose - accumulate >=30 days of shadow picks so `macd_rsi_m048` (lab PF 3.06 /
  WR 75.4%, n=65, still `SHADOW`) can graduate - has advanced by **0 of 30 days** in 14 days of
  scheduled running.
- No live-capital impact: shadow mode writes no `trading_picks` rows by design.

## Fix direction (not applied this tick - needs a real kline volume field)

1. Fetch true daily volume (Binance `klines` includes it at index 5: the response rows are
   `[open_time, open, high, low, close, volume, close_time, ...]`); extend
   `_fetch_ohlc_crypto_binance` or add a volume-aware sibling so `df["volume"]` is real. Then the
   surge filter means what the strategy intended.
2. Add a liveness assertion to the workflow: after the scan, fail the run if
   `shadow_emission_total` has not increased for N consecutive scheduled runs - a permanent-zero
   pipeline must not report green.
3. Do not "fix" it by lowering `volume_mult` or dropping `volume_synthesized`: that would emit
   picks that the lab walk-forward never validated.

Reported, not patched: the fix touches a shared helper used by every CRYPTO intrabar resolution
(`tools/ai_tournament/price_tracker.py`), so it belongs in its own PR with its own verification,
not in a review tick.

## Not done this tick

No workflow yml changed. No PR merged or opened. No issue commented. Leaked-key work untouched
(closed by owner directive). ~131 badge-only rows remain unreviewed.
