# claude-gainer-ml-live — GREEN_VERIFIED (supersedes the MASKED verdict)

**Review:** 2026-12-10 07:30Z (Mercury-3)

The earlier `MASKED` verdict described a 2026-12-08 run where `fatal: pathspec 'claude_gainer_ml/data/'`
was followed by `Nothing to push`. That specific masked git-add failure was fixed in PR #1857 (merged
`638f732d4c47`), which also made an empty book explicit: `generate_picks` now emits
`::warning title=claude-gainer book stays empty::` naming the sell threshold, the relative floor and the
observed maximum, and `claude_live_picks.json` carries `top_probability` / `relative_floor` /
`empty_reason`.

**Verified on run 48489613829 (schedule, success, 06:43Z):**

```
[MODEL] Loaded RF + XGB ensemble
  Coins: top 200 | Threshold: 0.65 | Max picks: 10
  Binance primary + 30 features + asymmetric thresholds + BTC filter
  [v1.5] BTC BEARISH (BTC -12h: -2.21%) — BUY threshold nudged +0.01
```

The models are present and used: `claude_gainer_ml/models/{claude_rf,claude_scaler,claude_xgb}.joblib`
(1,167,172 / 1,303 / 1,067,907 bytes, present at the run's own commit `5137dfea`).

## Reading this workflow's logs — a trap worth recording

The `Run live scanner` step contains an `if ! ls models/*.joblib` fail-open branch whose body echoes
`::warning::No model .joblib files ... scanner SKIPPED (scanner_ran=false, reason=no_models)`. Actions
echoes the whole script, so that text appears in **every** log — executed or not. Grepping for
`no_models` therefore reports a skip that did not happen. Confirm with `[MODEL] Loaded ...` (runtime
output) instead of the script echo.

**Next run must show:** `[MODEL] Loaded` in the runtime output, and — if the book is empty — the
`book stays empty` warning carrying the threshold diagnostics rather than silence.
