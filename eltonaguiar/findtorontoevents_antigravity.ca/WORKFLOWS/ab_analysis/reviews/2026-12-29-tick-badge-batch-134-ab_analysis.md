# Badge batch 134 - ab_analysis

- **Verdict:** GREEN_VERIFIED
- **Run:** [52456744213](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52456744213) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:45:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`gh run list --workflow ab_analysis.yml`); log read from `gh run view 52456744213 --log`.

## Mechanism

All 7 steps ran and wrote real artifacts (COT series ~11 KB each, correlation_regime.json 7,647 B, commodity_carry_momo.json 5,858 B, cot_step7_friction_adjusted_mc.json 3,339 B, system_pf_verification.json 349 B) and emitted 3 picks (1 LONG, 2 SHORT). Caveat: there are still no A/B-tagged picks, so the A/B comparison itself is vacuous until OLD/NEW models both run in production - the green badge covers the pipeline, not an A/B result.

## Cited runtime evidence (verbatim)

```
2026-12-29T05:29:57.5712133Z OK A/B summary → /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/ml_gatekeeper/data/ab_summary.json
2026-12-29T05:30:41.0341430Z   "generated_at": "2026-12-29T05:30:33.448939+00:00",
```

## What the next run must show

Fresh timestamp in the friction-adjusted JSON and a non-empty A/B comparison once tagged picks exist; the A/B summary line must still be written.
