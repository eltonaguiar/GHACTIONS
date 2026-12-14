# benchmark-comparison — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49082003277 (schedule, 2026-12-13T07:28:58Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T03:45Z

## Cited log lines

```
2026-12-13T07:29:31.0980573Z   PnL %                     -97.49%      -30.63%      -19.98%
2026-12-13T07:29:31.0981657Z   Max Drawdown %            -99.05%      -50.27%      -26.63%
2026-12-13T07:29:31.0982168Z   Alpha vs HODL:      -66.86%
2026-12-13T07:29:31.1329969Z No changes to benchmark report
```

## What this establishes

The job computed a fresh benchmark comparison over 2026-03-19..2026-12-13, printed a 101-trade result set and saved alpha_engine/data/benchmark_comparison.json. The file was byte-identical to the committed copy, so no commit was made — that is the manifest working, not a failure.

## Caveat

This is the clearest quantitative statement in the fleet that the live system is losing: -97.49% PnL against -30.63% for buy-and-hold BTC, -99.05% max drawdown, Sharpe -3.92. It is reported and nobody is paged. Worth an owner decision, not a workflow fix.

## Method

Run id resolved from this workflow's own `/actions/workflows/benchmark-comparison.yml/runs?branch=main&event=schedule` endpoint — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring after ANSI stripping; executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing, so no line here is source code printed into the log.
