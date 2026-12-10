# Money-Ready Registry Gate review — 2026-12-10

**Verdict: NEEDS_REVIEW — success was vacuous; the gate can also pass when a MONEY_READY class has no canonical PF.** This is a review, not a workflow fix.

## Latest run and evidence

- [Run 48443131235](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48443131235), workflow_dispatch on main at `70f1495bf92c7efe676c489be2b6cc0b33cfd378`, started 2026-12-10 00:49:32 UTC, concluded success at 00:51:12 UTC. [Job 148799784387](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48443131235/job/148799784387) completed successfully.
- Line numbers below refer to `gh run view 48443131235 --log` (one job), captured for this review. Selected non-secret log excerpts:

```text
398 Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
400 FRED_API_KEY not set — macro inputs disabled: fredgraph_csv unavailable (FRED backend exceeded 30s timeout); skipping FRED for the remaining series this run
401 all FRED backends failed for DTWEXBGS: FRED backend exceeded 30s timeout
402 [money_ready_verdict] WARNING: DSR gate SKIPPED for UNKNOWN -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.
403 [money_ready_verdict] WARNING: DSR gate SKIPPED for MEME -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.
404 [money_ready_verdict] WARNING: DSR gate SKIPPED for PENNY_STOCK -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.
405 [money_ready_verdict] WARNING: DSR gate SKIPPED for MUTUAL_FUND -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.
406 ci_gate_money_ready_vs_registry: no MONEY_READY classes — PASS
418 Money-Ready surface is consistent with the canonical pf_registry.
```

No class qualified for the comparison, so the run does not demonstrate that a MONEY_READY class was validated or that the blocking path works. The DSR skips and FRED failure are observed in this run; their effect on the verdicts is not established by this log.

## Actionable findings

1. [Gate source at the run SHA, lines 113–125](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/70f1495bf92c7efe676c489be2b6cc0b33cfd378/tools/ci_gate_money_ready_vs_registry.py#L113-L125) only warns when a MONEY_READY class lacks a registry PF, and does not add a failure. [Lines 143–159](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/70f1495bf92c7efe676c489be2b6cc0b33cfd378/tools/ci_gate_money_ready_vs_registry.py#L143-L159) can then print that every class clears the floor and return zero. Treat missing or undefined canonical PF as an evaluation failure; add a focused test for that case and one for the valid blocking path. This is a source-level defect, not an observed missing-PF event in this run.
2. The [workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/70f1495bf92c7efe676c489be2b6cc0b33cfd378/.github/workflows/money-ready-registry-gate.yml#L45-L53) installs the complete requirements without a pip cache. The run spent about 30 seconds installing dependencies and about 40 seconds in the gate, including a reported 30-second FRED timeout. Consider a dependency-keyed pip cache and investigate whether the network-dependent macro lookup is needed for this CI check without weakening its inputs.
3. The summary claims consistency even when no class was checked. Report the checked count and distinguish a no-eligible-class pass from an evaluated pass.

Two later-than-older-main branch runs [48284872209](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284872209) and [48265967321](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48265967321) failed with zero jobs. No cause is inferred from those runs. The latest main dispatch above succeeded.

The earlier `GREEN_VERIFIED` metadata is too broad for the latest evidence; it was not overwritten. No production code, workflow, or PR was changed by this review.
