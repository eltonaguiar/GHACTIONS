# Badge batch 134 - cross-db-audit

- **Verdict:** GREEN_VERIFIED
- **Run:** [52463597489](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52463597489) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:45:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`gh run list --workflow cross-db-audit.yml`); log read from `gh run view 52463597489 --log`.

## Mechanism

The audit joined live strategies to backtest coverage and uploaded its report artifact (19,776 B, ID 18120037930). It is a measurement job: its own warning that 689 production strategies have no backtest coverage is a finding about the estate, not a failure of the workflow, and the job legitimately exits green while reporting it.

## Cited runtime evidence (verbatim)

```
2026-12-29T06:22:17.8785491Z INFO Cross-DB audit done. Orphaned live strategies: 780 (real 689, source-scoped 91)
2026-12-29T06:22:18.7294776Z Artifact cross-db-audit-report successfully finalized. Artifact ID 18120037930
```

## What the next run must show

A fresh artifact ID and a matched/orphaned breakdown; the 689-coverage-gap number should fall as backtests are added.
