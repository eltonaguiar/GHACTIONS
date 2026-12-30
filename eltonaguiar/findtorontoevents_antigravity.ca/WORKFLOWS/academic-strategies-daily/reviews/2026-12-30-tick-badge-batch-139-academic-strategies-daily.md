# Badge batch 139 - academic-strategies-daily

- **Verdict:** GREEN_VERIFIED
- **Run:** [52528637985](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52528637985) (latest completed from this workflow's OWN runs endpoint, conclusion success, schedule, branch main, created 2026-12-29T13:15:56Z)
- **Reviewed:** 2026-12-30T04:40:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/academic-strategies-daily.yml/runs`; log read with `gh run view --log`; every quoted line asserted as a verbatim substring of the raw log (source-echo lines rejected).

## Mechanism

Builds the daily academic-strategy pick list (June2026 forward observation from 16 strategies) and writes alpha_engine/data/priority_picks.json.

## Cited runtime evidence (verbatim)

```log
Wrote 50 picks to alpha_engine/data/priority_picks.json
Total: 50 picks
n_picks: 50
[WARN] https://fapi.binance.com geo-restricted HTTP 451
```

## Caveat

Exchange feeds are geo-restricted from the runner (Binance HTTP 451, Bybit HTTP 403); funding intervals fall back to 8h assumptions. Picks are still produced (50) and the artifact is 75419 bytes.

## What the next run must show

Confirm the 8h funding fallback is acceptable, or route funding through a non-blocked source.
