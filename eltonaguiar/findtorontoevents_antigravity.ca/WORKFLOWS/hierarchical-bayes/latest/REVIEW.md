# hierarchical-bayes — RED
**Review:** 2026-12-13 12:12 EST (fleet review)
**Verdict:** RED — every strategy aborts at data load with zero assets; #2217 removed the warning-masking so dispatch runs now fail honestly, but the data defect remains.
**Evidence:**
- schedule run `49056962543` (2026-12-13T02:33:29Z, main 49e7d0eb) — `success` with 4x `Insufficient assets (0). Need >= 2 for hierarchical model.` then `##[warning]Bayesian model failed for {ema_crossover,bollinger_bounce,crypto_momentum_trend,rsi_mean_reversion}`. Same 4x pattern on 48457612005 (12-10), 48699147006 (12-11), 48919794035 (12-12).
- post-fix dispatch run `49133139834` (2026-12-13T16:18:05Z, 97c5cf53) — `failure`: step env renders `MYSQL_USER: ` and `MYSQL_DB: ` empty, then `##[error]Bayesian model failed for ema_crossover` etc.
- Repo secret inventory contains `MYSQL_PASSWORD` but no `MYSQL_USER` / `MYSQL_DB`; the workflow maps `secrets.MYSQL_USER` (line 42) and `secrets.MYSQL_DB` (line 44).
**Cause:** missing secrets leave the loader with 0 assets; the step's own defaults note claims a module default applies but the loader still returns 0.
**Fix:** add correct `MYSQL_USER`/`MYSQL_DB` secrets (or fix the defaults path), confirm assets>0, re-dispatch.
**Next run must show:** at least one strategy fitted (summary output, exit 0) — a run that still logs `Insufficient assets (0)` is not fixed even if it exits 0.
