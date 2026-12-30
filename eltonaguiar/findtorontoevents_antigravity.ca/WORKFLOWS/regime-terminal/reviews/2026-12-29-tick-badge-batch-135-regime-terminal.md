# Badge batch 135 - regime-terminal

- **Verdict:** GREEN_VERIFIED
- **Run:** [52656457899](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52656457899) (latest completed, conclusion success)
- **Reviewed:** 2026-12-30T02:25:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`/actions/workflows/regime-terminal.yml/runs?branch=main`); log read from the run-zip endpoint (`/actions/runs/52656457899/logs`) and checked against the step conclusions of `/actions/runs/52656457899/jobs`.

## Mechanism

Scanner produced regime state for 42 markets (Bull 11 / Bear 17 / Neutral 14), the bridge wrote the KIMI regime cache and alpha_engine/data/hmm_regime.json (42 symbols), and the 4-file commit was rebased and pushed. Caveats: repeated HMM `Model is not converging` warnings and `$MATIC-USD: possibly delisted` - data-quality signals, not run failures, but the non-convergence is worth an operator look.

## Cited runtime evidence (verbatim)

```log
2026-12-30T01:42:43.1724587Z   Markets: 42 | Bull: 11 | Bear: 17 | Neutral: 14
2026-12-30T01:42:43.1727371Z   Bridge complete.
2026-12-30T01:42:51.4273149Z Pushed successfully on attempt 1
```

## What the next run must show

`Bridge complete.` plus a successful push, and either fewer non-convergence warnings or an explicit decision to accept them; delisted symbols should drop out of the market list.
