# Evidence: alpha-quant-stack — GREEN_VERIFIED
**Review:** 2026-12-11, in-parent batch F (badge-only greens), adjudicated from the run log.
**Run:** [48741205261](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48741205261) — `workflow_dispatch`
**Verdict:** GREEN_VERIFIED

**Deciding runtime line**

```
2026-12-11T08:00:04.8417351Z [quant-stack-gate] OK: scanner.py merges all 3 quant-stack strategies into the full-cycle strategy set
```

**Corroborating lines**

```
2026-12-11T08:00:04.8416305Z [quant-stack-gate] 3 strategies registered: ['kama_atr_trend', 'kama_mean_reversion', 'kama_regime_adaptive']
before the fix, run 48738128679 07:40:37.4391067Z [QUANT STACK] Done. then 07:40:37.5332603Z No data changes to commit
```

**Assessment.** was VACUOUS_NOOP: scan mode imported the registry, printed three names and exited -- 48 runs/day, 60/60 green, median 64 s (~51 runner-minutes/day, zero output). The strategies are executed by alpha_engine/scanner.py in dynamic-alpha-engine.yml. Fixed in PR #2114 (squash b9956455): scan mode now asserts registry contents, callability and both scanner.py merge lines, cron dropped to '17 6 * * *'. Verified on the merged sha by run 48741205261 (success, 72 s).

**Next run must show:** the gate's OK line, and any failure must name the missing strategy or merge line.
