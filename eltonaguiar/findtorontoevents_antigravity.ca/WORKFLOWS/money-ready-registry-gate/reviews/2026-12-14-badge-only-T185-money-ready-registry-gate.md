# badge-only T185 - `money-ready-registry-gate`

- run: [48443131235](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48443131235)
- event: workflow_dispatch created `2026-12-10T00:49:32Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-10T00:51:08.1800083Z ci_gate_money_ready_vs_registry: no MONEY_READY classes — PASS`
- supporting: `2026-12-10T00:51:07.8483856Z [money_ready_verdict] WARNING: DSR gate SKIPPED for UNKNOWN -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.`
- supporting: `2026-12-10T00:51:08.0307801Z [money_ready_verdict] WARNING: DSR gate SKIPPED for MEME -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.`
- supporting: `2026-12-10T00:51:08.0308945Z [money_ready_verdict] WARNING: DSR gate SKIPPED for PENNY_STOCK -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.`
- supporting: `2026-12-10T00:51:08.0310162Z [money_ready_verdict] WARNING: DSR gate SKIPPED for MUTUAL_FUND -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.`
- supporting: `2026-12-10T00:50:29.8146043Z FRED_API_KEY not set — keyed FRED backends (fred_json, fredapi, pandas_datareader) disabled; using the keyless rungs (public mirrors, then fredgraph_csv)`
- note: Not a scheduled workflow: triggers are push/pull_request on 5 paths + workflow_dispatch, 24 runs all success (1.4 min avg), latest completion 2026-12-10T14:05:52Z (PR). Ran the gate for real, but it passes vacuously: 'no MONEY_READY classes — PASS' while 4 classes (UNKNOWN, MEME, PENNY_STOCK, MUTUAL_FUND) had their DSR gate SKIPPED for missing n_trials baselines; FRED_API_KEY is not set in the run env (keyless fallback used, fredgraph_csv timed out this run). Warning only, not filed.
- run id resolved from this workflow's own `money-ready-registry-gate.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 12:09 EST
