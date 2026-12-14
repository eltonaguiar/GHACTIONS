# badge-only T185 - `ml-health-monitor`

- run: [49284421475](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49284421475)
- event: schedule created `2026-12-14T12:18:08Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T12:18:43.2835561Z Summary: 2/8 systems healthy`
- supporting: `2026-12-14T12:18:43.2824532Z ⬛ ML Crypto Predictor [OFFLINE]`
- supporting: `2026-12-14T12:18:43.2825917Z ⬛ Battleground A (XGBoost Filter) [OFFLINE]`
- supporting: `2026-12-14T12:18:43.2827762Z ⬛ Battleground B (Regime) [OFFLINE]`
- supporting: `2026-12-14T12:18:43.2829027Z ⬛ Battleground C (GRU-Attention) [OFFLINE]`
- supporting: `2026-12-14T12:18:43.2830279Z ⬛ Crypto ML Edge [OFFLINE]`
- supporting: `2026-12-14T12:18:43.2834101Z ⬛ RL Agent (PPO) [OFFLINE]`
- note: Advisory health report prints real state: Mercury 2 and Claude Gainer ML HEALTHY, 6 systems OFFLINE, 'Summary: 2/8 systems healthy'. Same 2/8 in 49227299125 (2026-12-14T06:28:42Z) -> the report is being produced (not a no-op), it just reports a mostly-offline estate and exits green. Warning only; not filed.
- run id resolved from this workflow's own `ml-health-monitor.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 12:09 EST
