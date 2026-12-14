# Review - hierarchical-bayes

- **Seat:** hermes-cron-fleet-review (fleet review routine)
- **Date:** 2026-12-14
- **Verdict: COST_DEFECT** (was RED — the convergence defect it cited is fixed)

## What changed since the 2026-12-13 RED

PR #2230 (non-centred parametrization) merged 2026-12-13T22:09:50Z. The current main is healthy on
convergence:

```
2026-12-14T02:37:12Z Convergence: chains=4 divergences=0 max_rhat=1.0038896152178884 min_ess=1498.39
2026-12-14T02:37:12Z Convergence gate: PASSED
...
2026-12-14T02:38:27Z Strategies with a converged fitted model: 6/6
2026-12-14T02:38:27Z Converged posterior tables published: 6/6
```

Run `49199310219` (schedule, main, head `24e3c6ca`, success, 4m22s, 2026-12-14T02:34Z).

## Remaining defect (unchanged, and why this is COST_DEFECT not GREEN)

The posterior tables have **no consumer** — `output_chain.state = dropped` still holds:
`bayes_out/*.json` (6 files, 4,747 B, artifact id 16711592679) is uploaded as a retention-limited
GH artifact only; there is no repo file and no non-writer reader on main. So the workflow passes, does
real work, and burns ~4.4 runner-minutes per fire on output nothing reads — the corpus definition of
COST_DEFECT ("passes but burns avoidable minutes").

## Next run must show

A reader for `bayes_out/` (repo file + consumer, or a DB write via `--write-db`) would move this to
GREEN_VERIFIED. Absent that, the VERDICT stays COST_DEFECT however clean the convergence gate is.
