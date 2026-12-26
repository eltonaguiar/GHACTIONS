# Review: specialized-scanners

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51955066871 (success, schedule, main, 2026-12-26 08:34 EST)
**Verdict: GREEN_VERIFIED (with caveats)** · workflow_state: active · batch 88 (T393)

## Evidence

>   ROCKET SCANNER - Finding 5 Crypto Rockets
> [+] Found 14 raw candidates
>     -> WR: 39.5%, Avg Return: -0.097%, Trades: 43
> Symbols scanned: 30
> Total picks: 2
> [TSMOM] 2 candidates selected (SELL)
> [main 9cd3a732] data: specialized scanner picks update [2026-12-26_13:36] [skip ci]
>  3 files changed, 181 insertions(+), 110 deletions(-)
> Push failed on attempt 1, backing off 6s...
> Pushed successfully on attempt 2
>    34f8dd0f1..19a05de05  HEAD -> main

## What it did

Ran all three scanners - Rocket Scanner (100 symbols scanned, 14 raw candidates, top-5 picks written), SHORT-Dominant Engine (30 symbols, 2 SHORT picks), TSMOM (20 symbols, 2 SELL candidates) - wrote rocket_picks.json / short_dominant_picks.json / tsmom_picks.json, committed 3 files (+181/-110) as 9cd3a732 and pushed 34f8dd0f1..19a05de05 on attempt 2 after a real `! [rejected] HEAD -> main (fetch first)` on attempt 1.

## Caveats

- Every scanner step is masked with `|| echo "... failed (non-fatal)"`, so a scanner crash would still leave the job green. This run each one printed its real output, so none is proven failing - but green does not prove all three succeeded.
- `BINANCE_FUTURES_DISABLED=True` for the session: `All funding rate sources failed for BTCUSDT` and `Cannot compute futures premium for BTCUSDT (perp=None, spot=49403.78)` - the regime read is degraded (FGI override 15 Fear -> BEAR).
- Pick quality is weak: e.g. PNUTUSDT SHORT backtested WR 39.5% with Avg Return -0.097%, CRVUSDT LONG 35.1% / -0.27%, SAHARAUSDT LONG 31.8% / -0.329%. The Top-5 confidence figures are 46-59% WR.
- The `git add ... 2>/dev/null || true` line can hide a missing picks file; here all three files were listed by `ls -la` before the commit.

## Next run must show

The same three JSON files committed, and ideally a scanner with an unmasked exit so a crash cannot hide behind `|| echo`.
