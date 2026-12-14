# copy-trader-intelligence — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49189719551 (schedule, 2026-12-14T01:08:53Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T01:40Z

## Cited log lines

```
2026-12-14T01:34:27.7944758Z   [AUDIT] Wrote 111 high-score picks to highscore_active_picks.json
2026-12-14T01:36:12.9470782Z Pushed 0f170bb02 on index-only attempt 1
```

## What this establishes

Real scan of 4 venues: 111 high-score picks + 100 clone picks written, 537-pick pattern file rebuilt, then committed to main. Caveat: 6 of 10 OKX copytrading mirrors returned '[WARN] All OKX mirrors failed' and the Bitget/Gate.io leaderboards fell back to seed traders; the run still produced 4 OKX picks and 12 Bybit picks.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`); log text read from the run's own log zip; source echoes (`[command]`, YAML bodies) excluded from the citations above.
