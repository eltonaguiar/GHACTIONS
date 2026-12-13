# badge-only batch P — 2026-12-13T15:35Z re-verification

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: the first 8 active *scheduled* workflows alphabetically after `ghcopilot-paper-monitor` (batch O's last row). `guard-ops-workflows` was skipped — its triggers are `push`/`workflow_dispatch` only, so it can never carry a scheduled badge. Every run id below was resolved from that workflow's own `/actions/workflows/{file}.yml/runs?branch=main&event=schedule` endpoint, and every cited line is a verbatim runtime line from the run's own log zip.

| slug | run | attempt | created | verdict | cited line |
|---|---|---|---|---|---|
| goldmine-tracker | 49080092497 | 1 | 2026-12-13T07:06:41Z | GREEN_VERIFIED | `2026-12-13T07:06:45.4570101Z Status: {"status":{"stale_sports_picks":0,"stale_meme_picks":0,"stale_penny_picks":0,"consolidated_missing_price":0,"active_alerts"` |
| growth-stock-screener-daily | 48804239548 | 1 | 2026-12-11T14:36:51Z | GREEN_VERIFIED | `2026-12-11T14:40:40.6971675Z Pushed successfully on attempt 1` |
| guard-bare-git-add | 49081547372 | 1 | 2026-12-13T07:23:35Z | GREEN_VERIFIED | `2026-12-13T07:24:05.7534440Z OK: no bare `git add -A` / `git commit -a` in workflows or scripts.` |
| h004-backtest | 47764827921 | 1 | 2026-12-07T06:34:24Z | GREEN_VERIFIED | `2026-12-07T06:36:25.1543960Z Pushed successfully on attempt 1` |
| h103-forward-logger | 46668893278 | 1 | 2026-12-01T14:34:12Z | GREEN_VERIFIED | `2026-12-01T14:35:21.8117456Z Pushed successfully on attempt 1` |
| hc-parity | 47860290193 | 3 | 2026-12-07T15:56:55Z | RED | `2026-12-07T16:52:56.2796958Z ##[error]Process completed with exit code 1.` |
| hierarchical-bayes | 49056962543 | 1 | 2026-12-13T02:33:29Z | SILENT_FAILURE | `2026-12-13T02:34:30.6215602Z Insufficient assets (0). Need >= 2 for hierarchical model.` |
| hindsight-learner | 49126875860 | 1 | 2026-12-13T15:18:46Z | GREEN_VERIFIED | `2026-12-13T15:22:15.6204791Z   ANALYSIS COMPLETE` |

**Result: 6 GREEN_VERIFIED, 1 RED, 1 SILENT_FAILURE.**

Two verdicts are findings, not green rows:

- **hierarchical-bayes — SILENT_FAILURE.** Green badge, zero work. All four strategies print `Insufficient assets (0). Need >= 2 for hierarchical model.` and are skipped; the `|| echo "::warning::..."` wrapper hides every non-zero exit. `MYSQL_USER:` and `MYSQL_DB:` render empty in the step env (the YAML maps `secrets.MYSQL_USER` / `secrets.MYSQL_DB`, neither of which exists in the repo). Verified chronic across 2026-12-10/11/12/13 schedule runs, all `success`. This **corrects** the 2026-12-11 batch-P row that scored the same symptoms GREEN_VERIFIED while noting "all 4 models emitted ##[warning] failed". Fix shape: add the missing secrets (or drop the DB dependency) and remove the swallowing `|| echo`, so the job fails (or the aggregator step fails) when zero models fit.
- **hc-parity — RED.** Newest schedule run is still 2026-12-07 with `run_attempt 3` (two re-runs also failed). Failing step: `7. Run HC parity test`. Cause line: `[hc-parity] picks=3500 divergent=1` → exit 1. A 2026-12-09 dispatch succeeded, so the red is schedule-only but not fixed; the next Monday cron will red again.

Cadence caveats (not staleness): growth-stock-screener-daily is Mon-Fri (newest 2026-12-11), h004-backtest weekly Mon (newest 2026-12-07), h103-forward-logger monthly 1st (newest 2026-12-01).

Verification: all 8 log zips opened as `PK`, 8/8 `conclusion` read from the API, 0 `##[error]` lines in the seven non-red logs and exactly 1 in hc-parity; 0 `Traceback` lines anywhere. Error counts per log: goldmine 0, growth 0, guard 0, h004 0, h103 0, hc-parity 1, hierarchical-bayes 0 (its failures are `##[warning]`, which is the defect), hindsight 0.

Not covered by this batch: the ~200 scheduled rows after `hindsight-learner`; the Auto-Shutdown HARD_STOP sources; the Polymarket 410 fetcher; the 12 open Dependabot alerts (1 critical).
