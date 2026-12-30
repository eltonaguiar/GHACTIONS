# Badge batch 140 - anti-overfit-gate

- **Verdict:** GREEN_VERIFIED
- **Run:** [52459010918](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52459010918) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-29T05:46:14Z)
- **Reviewed:** 2026-12-30T05:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read with `gh run view --log`; every quoted line asserted as a verbatim substring of the raw log (source-echo lines rejected).

## Mechanism

Nightly cron run of the anti-overfit gate: DSR/PBO/WFE checks over the top source systems. The gate reports FAIL for every gated source and the cron path turns that into a ::warning instead of a step failure (the workflow header documents blocking-on-PR, advisory-on-cron).

## Cited runtime evidence (verbatim)

```log
RESULT: FAIL
[FAIL] kimi_riseoftheclaw  (n=1661)
        - DSR 0.0018 < 0.95 (multiple-testing correction not survived)
##[warning]gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output
```

## Caveat

This is a gate whose verdict is FAIL: 0 of the gated sources (kimi_riseoftheclaw, luxalgo_filters, battleground, alpha_engine, super_signals) clears DSR >= 0.95, and PBO is not evaluable for most (no peer matrix). Advisory-on-cron is documented as intentional, so the green badge is honest for execution but must not be read as "no overfit".

## What the next run must show

If a source ever passes, the log should show a [PASS] line. Until then the row is a caveated green, not a pass.
