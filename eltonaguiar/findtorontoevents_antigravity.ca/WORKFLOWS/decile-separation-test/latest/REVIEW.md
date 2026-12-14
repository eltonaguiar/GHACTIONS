# decile-separation-test — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49079161932 (schedule, attempt 1, created 2026-12-13T06:56:04Z, Decile Separation Test)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T05:10Z

## Cited log lines

```
2026-12-13T06:56:30.0305890Z   Total scored picks: 117
2026-12-13T06:56:30.0306185Z   Verdict: INVERTED
2026-12-13T06:56:30.0306485Z   Top-Bottom WR gap: -40.9%
2026-12-13T06:56:30.0307094Z   Top decile PF: 0.05
2026-12-13T06:56:44.1242907Z Pushed successfully on attempt 2
```

## What this establishes

The test ran on 117 scored picks, computed a full decile report, wrote `alpha_engine/data/decile_test.json` (288 insertions / 243 deletions) and pushed it on retry 2 after a `fetch first` rejection on attempt 1 — which is the retry loop working, not a failure.

## Caveat

The computed result is bad and the workflow does not care: `Verdict: INVERTED`, top-minus-bottom win-rate gap `-40.9%`, monotonicity `-0.0061`, information ratio `-2.64`, top decile PF `0.05` against bottom decile PF `1.25` and 117 picks. The top of the ranking is worse than the bottom, i.e. the scoring inverts. This is a report generator with `exit 0` and no gate, so an inverted ranking publishes as a green badge every day. The deflation finding belongs to the model owners (`alpha_engine/data/closed_picks.json` scoring), not to this workflow's plumbing.

## Method

Run id resolved from this workflow's own `/actions/workflows/decile-separation-test.yml/runs?branch=main&per_page=10` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`/`printf` source, `print(` source, YAML bodies) were excluded before framing — where a fact could not be established from a log line it is labelled as external evidence and sourced.
