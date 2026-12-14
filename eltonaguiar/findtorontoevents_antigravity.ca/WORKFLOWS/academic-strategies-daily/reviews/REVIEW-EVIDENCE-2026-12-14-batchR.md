# academic-strategies-daily — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49114409281 (schedule, 2026-12-13T13:17:51Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T02:50Z

## Cited log lines

```
2026-12-13T13:23:38.2201215Z 2026-12-13 13:23:38,219 [__main__] Wrote 55 picks to alpha_engine/data/priority_picks.json
2026-12-13T13:23:38.4052875Z Merged: existing=31 new_in_priority=55 added=55 total=85
2026-12-13T13:23:45.1308048Z Pushed successfully on attempt 1
```

## What this establishes

A real emission cycle: 55 picks written and merged into active_picks.json (85 total), committed and pushed, with 'hub-vintage-guard: OK' and 'source-reversion-guard: OK' both passing before the push.

## Caveat

Two flagship families did not run: '[alpha_engine.eight_class_flagship_strategies] BOND flagship failed: No module named 'alpha_engine.bond_real_rate_momentum'' and the same ModuleNotFoundError twice under june2026_research_candidates. Every price series came back HTTP 451 (Binance) or 403 (Bybit) and the run fell back to OKX premiumIndex (549 rows, attributed okx_swap). The picks that were emitted are real; BOND/MEME output is absent for a packaging reason, not a market reason.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`) — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring of it; executor echoes (`[command]`, step `with:` blocks, YAML bodies) were excluded, so no line here is source code printed into the log.
