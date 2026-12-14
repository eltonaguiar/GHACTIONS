# backtest-and-deploy — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49162705747 (schedule, 2026-12-13T20:55:46Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T03:45Z

## Cited log lines

```
2026-12-13T20:59:55.3414038Z  Deployed 18 files to kimi-claw/ on ***
2026-12-13T21:00:19.0938660Z    https://torontoevent.net/riseoftheclaw.html (200)
2026-12-13T20:59:38.2497221Z   Scan log updated — 94 algos | categories: crypto(19p), stock(18p), meme(0p), penny(2p), forex(0p), skyrocket(0p)
2026-12-13T20:59:21.8864979Z   [WARN] connors-r3-scout crashed on SPY: signal_connors_r3() takes 2 positional arguments but 3 were given
```

## What this establishes

The backtest+deploy job deployed 18 files and four URLs answered 200 at 21:00Z, and the scanner emitted a full scan log (94 algos, 39 raw picks, 23 unique symbols). The deploy half is genuinely working.

## Caveat

Six scouts never produce a signal: connors-r3-scout, williams-r-reversion-scout, triple-rsi-scout, macd-rsi-4h-scout, fear-greed-contrarian-scout and crypto-cross-momentum-scout each crash on every symbol (59 crashes in this run). KIMI_RISEOFTHECLAW/live_scanner.py:9041 tests `len(sig_params) >= 4` and otherwise calls `func(symbol, df, data)`; a 2-argument function therefore always gets 3 arguments, and the retry at 9047 repeats the same call. The fix is to branch on 2/3/>=4 params. The badge stays green because the crashes are printed as [WARN].

## Method

Run id resolved from this workflow's own `/actions/workflows/backtest-and-deploy.yml/runs?branch=main&event=schedule` endpoint — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring after ANSI stripping; executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing, so no line here is source code printed into the log.
