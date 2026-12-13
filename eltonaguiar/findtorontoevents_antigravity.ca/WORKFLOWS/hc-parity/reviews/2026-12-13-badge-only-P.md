# hc-parity badge-only P (2026-12-13 re-verification)

- run: [47860290193](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47860290193)  (attempt 3)
- event: `schedule` created `2026-12-07T15:56:55Z`  branch `main`
- verdict: RED (REAL_DEFECT)
- cited (verbatim): `2026-12-07T16:52:56.2796958Z ##[error]Process completed with exit code 1.`
- second cited line: `2026-12-07T16:52:56.2689394Z [hc-parity] picks=3500 divergent=1 js=0.15s py=0.01s -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/tools/data/hc_parity_baseline.json`
- note: Weekly cron (Mon 15:55) and still the newest schedule run; run_attempt 3 means two re-runs also failed. Failing step named via /runs/{id}/jobs: step 7 `Run HC parity test`. The parity tool itself printed `picks=3500 divergent=1`, i.e. 1 of 3500 picks diverges between the JS and Python evaluators, and it exits 1 on divergence. A 2026-12-09 workflow_dispatch (48276057930) succeeded, so this reds again on the next cron — no fix has landed since 2026-12-07.
- source: own `/actions/workflows/{slug}.yml/runs?branch=main&event=schedule`
- correction: supersedes the 2026-12-11 badge-only P row where noted.
