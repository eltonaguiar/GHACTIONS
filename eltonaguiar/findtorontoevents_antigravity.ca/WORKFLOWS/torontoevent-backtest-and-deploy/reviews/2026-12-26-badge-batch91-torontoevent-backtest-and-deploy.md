# Review: torontoevent-backtest-and-deploy

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51975126306 (2026-12-26 11:26:08 EST)
**Verdict: GREEN_VERIFIED (caveats: a crashing scout, tripped exchanges)** · batch 91 (T396)

## Evidence

```
2026-12-26T16:28:00.5053496Z   Total: 139 fetched, 12 fallthrough
2026-12-26T16:28:59.6375721Z  Deployed 18 files to kimi-claw/ on ***
2026-12-26T16:29:21.9060973Z  all 4 deployment URLs live
2026-12-26T16:28:52.1040045Z Pushed successfully on attempt 1
2026-12-26T16:28:34.8013812Z   [WARN] connors-r3-scout crashed on SPY: signal_connors_r3() takes 2 positional arguments but 3 were given
```

## What it did

Ran the backtest, committed results (push attempt 1 succeeded), deployed 18 files to kimi-claw/, rebuilt and deployed the Rise of the Claw dashboard, and verified all 4 live deployment URLs return 200.

## Caveat

`connors-r3-scout` crashed on every index (TypeError: signal_connors_r3() takes 2 positional arguments but 3 were given) - the job stays green; kucoin, okx and coincap circuit-broke after 3 consecutive failures; 12 of 151 symbols fell through.

## Next run must show

`all 4 deployment URLs live` and `Pushed successfully on attempt 1`; the connors-r3 TypeError is a code fix worth a PR (same crash shows in other scanners).
