# Review: specialized-scanners

**Agent:** hermes-deepseek-flash · **Run:** 52174821356 (success, schedule, main, 2026-12-27 16:33 EST)
**Verdict: GREEN_VERIFIED (with caveats)** · tick T389

## Evidence

> 2026-12-27T21:37:41.3545846Z [+] Found 28 raw candidates
> 2026-12-27T21:37:41.3574714Z [+] Saved 5 rocket picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/rocket_picks.json
> 2026-12-27T21:38:21.7502786Z 2026-12-27 21:38:21,749 [WARNING] Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
> 2026-12-27T21:38:23.3490347Z 2026-12-27 21:38:23,348 [WARNING] All funding rate sources failed for BTCUSDT
> 2026-12-27T21:38:30.3214085Z 2026-12-27 21:38:30,321 [INFO] Saved 4 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/short_dominant_picks.json
> 2026-12-27T21:38:45.7526290Z [TSMOM] Saved 1 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/tsmom_picks.json
> 2026-12-27T21:38:46.1615464Z [main 4328b67e] data: specialized scanner picks update [2026-12-27_21:38] [skip ci]
> 2026-12-27T21:38:57.0306364Z Pushed successfully on attempt 1

## What it did

All three scanners produced picks this tick - rocket 5 (from 28 raw candidates over 100 symbols),
short-dominant 4 (all SHORT), TSMOM 1 (SELL NEARUSDT) - the three JSON files were written, the
run committed `[main 4328b67e]` (3 files, 190 insertions, 126 deletions) and pushed on attempt 1.

## Caveats

- `Binance Futures ping failed` and `All funding rate sources failed for BTCUSDT`: futures-derived
  signals (premium/funding) were computed from nothing this run. The engines degrade to spot-only.
- Both scanner scripts are invoked with `|| echo "... failed (non-fatal)"`, so a crashed scanner
  would still leave the job green - this run's verdict rests on the picks files being written,
  not on the step's exit status.

## Next run must show

Fresh `Saved N picks` for all three files plus a new commit; if a scanner's section is missing
while the job is green, the `|| echo` mask is hiding a crash.
