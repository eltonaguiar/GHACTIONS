# hierarchical-bayes badge-only P (2026-12-13 re-verification)

- run: [49056962543](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49056962543)  (attempt 1)
- event: `schedule` created `2026-12-13T02:33:29Z`  branch `main`
- verdict: SILENT_FAILURE (SILENT_FAILURE)
- cited (verbatim): `2026-12-13T02:34:30.6215602Z Insufficient assets (0). Need >= 2 for hierarchical model.`
- second cited line: `2026-12-13T02:34:36.5236479Z ##[warning]Bayesian model failed for rsi_mean_reversion`
- note: CORRECTION of the 2026-12-11 GREEN_VERIFIED row. The job is green because every model invocation is wrapped `|| echo "::warning::Bayesian model failed for $strategy"`, so the non-zero exit of all four strategies is swallowed. All four (ema_crossover, bollinger_bounce, crypto_momentum_trend, rsi_mean_reversion) print `Insufficient assets (0)` and never fit a model — the workflow does zero Bayesian work nightly. Cause is visible in the same log: the step env renders `MYSQL_USER:` and `MYSQL_DB:` EMPTY (the YAML maps `secrets.MYSQL_USER` / `secrets.MYSQL_DB`, which do not exist in this repo), so the loader finds no assets. Chronic, not a one-off: 2026-12-10 (48457612005), 12-11 (48699147006), 12-12 (48919794035) and 12-13 all show the same 4x warning pattern and all concluded success. The workflow's own "Alert on failure" step can never fire.
- source: own `/actions/workflows/{slug}.yml/runs?branch=main&event=schedule`
- correction: supersedes the 2026-12-11 badge-only P row where noted.
