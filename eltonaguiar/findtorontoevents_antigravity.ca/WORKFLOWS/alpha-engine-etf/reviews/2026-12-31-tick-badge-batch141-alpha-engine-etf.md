# Badge batch 141 - alpha-engine-etf

- **Verdict:** GREEN_VERIFIED
- **Run:** [52872430885](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52872430885) (latest completed from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T00:41:03Z, head 4974f020, attempt 1)
- **Reviewed:** 2026-12-31 00:53:56 EST by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/alpha-engine-etf.yml/runs` via `gh run list --workflow alpha-engine-etf.yml`; job log read from `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/<job>/logs`; every quoted line asserted as a verbatim substring of the raw (ANSI-stripped) log; source-echo lines rejected.

## Mechanism

Emits ETF picks with two emitters plus a decay-shorts generator, then commits and pushes the three data files to main through a retry loop.

## Cited runtime evidence (verbatim)

```log
[etf_spike] strategies=8 symbols=80
[etf_spike] wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/active_picks_etf_draft.json — picks=10
[etf_sector_emitter] VIX=16.8 — gate clear, proceeding with rotation
[etf_sector_emitter] Generated 11 ETF picks across 8 strategies
>> SHORT SOXS @ $39.85 | vol=198% | conf=71% | SOXX 20d=-4.7%
[main 1062a08f] Add ETF picks from emitter [skip ci]
3 files changed, 191 insertions(+), 168 deletions(-)
Push attempt 1 failed, retrying in 23s...
Pushed on attempt 2
```

## Caveat (measured, not assumed)

The push needed a retry: attempt 1 lost a ref-lock race (`! [remote rejected]   main -> main (cannot lock ref ...)`) and attempt 2 succeeded. 4 of the 8 sector strategies produced 0 picks. Binance Futures was disabled for the session (`Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session`), so no futures data fed the run. The push output also reports 4 Dependabot vulnerabilities (2 critical, 2 high) on the default branch. Green here means picks were generated and landed, not that every strategy fired.

## What the next run must show

Per-strategy gate reasons for the four 0-pick sector strategies, and the push attempt count, so retries and empty strategies are visible in the log.
