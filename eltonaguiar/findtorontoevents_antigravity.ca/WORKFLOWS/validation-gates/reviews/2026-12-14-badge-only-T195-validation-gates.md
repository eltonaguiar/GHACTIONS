# badge-only T195 - `validation-gates`

- run: [49418748393](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49418748393)
- event: pull_request created `2026-12-14T23:23:02Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T23:24:47.5189355Z All hard gates passed.`
- supporting: `2026-12-14T23:24:05.3532876Z ============================== 26 passed in 7.12s ==============================`
- supporting: `2026-12-14T23:24:06.7369510Z ============================== 22 passed in 0.96s ==============================`
- supporting: `2026-12-14T23:24:47.5184624Z FOREX: verdict=NOT_READY dsr_ok=None pbo_ok=None n=513`
- supporting: `2026-12-14T23:24:47.5186484Z CRYPTO: verdict=NOT_READY dsr_ok=False pbo_ok=None n=637`
- supporting: `2026-12-14T23:24:47.4442084Z [money_ready_verdict] WARNING: DSR gate SKIPPED for MEME -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.`
- supporting: `2026-12-14T23:24:46.3944359Z 2026-12-14T23:24:46 [WARNING] all FRED backends failed for DTWEXBGS: FRED backend exceeded 30s timeout`
- note: GREEN_VERIFIED — 219 runs, PR/push gate (no schedule). Run 49418748393 (PR, 2026-12-14 23:23Z): 26 anti-overfit tests + 22 profit-program tests passed, py_compile OK, hard-gate script printed 10 per-class verdicts (FOREX/EQUITY/CRYPTO/COMMODITY NOT_READY, ETF/FUTURES/MEME/PENNY_STOCK/BOND/MUTUAL_FUND INSUFFICIENT_DATA) then `All hard gates passed.` Repeated known observations: FRED DTWEXBGS times out after 38 s and continues without macro inputs; DSR gate SKIPPED for MEME / PENNY_STOCK / MUTUAL_FUND (no NB_TRIALS_BY_CLASS entry). Both were already recorded in the 2026-12-10 MausBot review; unchanged.
- run id resolved from this workflow's own `validation-gates.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 18:31 EST
