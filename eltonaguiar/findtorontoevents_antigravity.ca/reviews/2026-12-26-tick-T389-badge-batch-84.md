# Badge batch 84 (T389) - 8 rows, alphabetical continuation after `regime-detector`

Reviewed 2026-12-26 07:55 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered); run ids resolved from each
workflow's own `runs` endpoint; logs read with `gh run view <id> --log` and only timestamped runtime
lines quoted (echoed `run:` blocks and `[command]` boilerplate rejected).

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| regime-terminal | 51946330827 | GREEN_VERIFIED (data caveat) | `[main d1a0e282] Regime Terminal scan: 2026-12-26 12:18 UTC [skip ci]` / `4 files changed, 151 insertions(+), 151 deletions(-)` / `hub-vintage-guard: OK` / `Pushed successfully on attempt 1` |
| research-orchestrator | 51910054853 | SILENT_FAILURE | `fire_class_p1.py: error: argument --class: invalid choice: 'bond' (choose from commodity, crypto, equity, etf, futures)` / `[swarm-run] all engines skipped; nothing to run.` / `[main 8060355a] chore(research): weekly orchestrator refresh 2026-12-26 [skip ci]` / `113 files changed, 25010 insertions(+), 49 deletions(-)` / `Pushed successfully on attempt 1` |
| resolver-step5-6-backfill | 45740917859 | BY_DESIGN (disabled, dry-run) | `TOTAL rows the APPLY pass would change: 315` / `DRY-RUN - no writes performed. Backup table at_raw_picks_bak_45740917859 left in place` |
| resolver-step7-apply | none | BY_DESIGN (disabled, never ran) | workflow `disabled_manually` (283086441); its runs endpoint is empty |
| riseoftheclaw-weekly-backtest | 50576927733 | GREEN_VERIFIED (caveats) | `Promoted: 4  \|  Eliminated: 21  \|  Still testing: 2` / `Saved: data/backtest_rankings.json  data/backtest_detail.json` / `Deployed 2 files to findtorontoevents.ca` |
| robust-edge-miner | 51873319078 | GREEN_VERIFIED (artifact-only) | `cells_tested=100 cohort_n=4000 robust=6 known=[] new=6` / `Artifact entry-cell-scan-robust has been successfully uploaded! Final size is 5643 bytes. Artifact ID is 17881604123` |
| rsi5070-forward-snapshot | 51917171919 | GREEN_VERIFIED | `verdict: 'CONDITIONAL TRACKING EXCEPTION - forward-shadow only, NEVER sized. net PF 1.0669532790393923 (CI-LB 0.8835) on n=454 honest intrabar trades, IS/OOS 0.988/1.136'` / `schema OK \| n=454/150 \| net_ci_lb=0.8835 \| wr30=40.0` / `Pushed successfully on attempt 2` |
| runner-smoke-test | 51676370774 | RED_UNVERIFIABLE | latest runs are push-triggered failures (`conclusion=failure`, sha `eea0ecd2`); `gh run view 51676370774 --log` returns `failed to get run log: log not found`. Last success is 2026-12-08. |

## Notes per finding

### research-orchestrator (51910054853) - the real find
- Green badge, 113 files / +25,010 lines committed and pushed - and **no research ran**. Two classes of
  failure are both downgraded to warnings by the workflow:
  - `fire_class_p1.py` rejects two of the class names the orchestrator passes it:
    `invalid choice: 'bond'` and `invalid choice: 'forex'` (choices are commodity, crypto, equity, etf, futures).
    The step wraps it as `python -m tools.research.fire_class_p1 --class "$cls" || echo "::warning::P1 failed for $cls"`.
  - every swarm engine was skipped for missing keys (`SKIP cerebras/deepseek/xai: no API key in env`),
    `[swarm-run] all engines skipped; nothing to run.` - three times, once per class.
- So the commit is empty research scaffolding, and the artifact upload (3,648 files, 9.4 MB) packages it.
  Fix shape: validate the class list against the script's choices (or map bond->futures, forex->futures),
  and make "all engines skipped" a failure (or at least a `::error::`) instead of a green no-op.

### regime-terminal (51946330827)
- Real scan and real push (`4 files changed`, `Pushed successfully on attempt 1`, commit `d1a0e282`).
- Data caveat: `[WARN] MATIC-USD: insufficient data (0 rows)` (earlier `$MATIC-USD: possibly delisted; no timezone found`)
  while `FLOKI-USD: 730 bars` printed `$0.00` in its signal row - a zero price for a loaded symbol would poison
  anything that ranks or sizes on it. A newer run (51948859073) is in progress; verdict is on the last completed one.

### resolver-step5-6-backfill (45740917859) / resolver-step7-apply
- step5-6 is `disabled_manually` (283086440) and its only run (dispatch, 2026-11-26) was a **dry run**: it changed
  nothing and left backup table `at_raw_picks_bak_45740917859` behind (the log itself says to drop it manually).
  Preflight: 309 bare FOREX rows, 6 junk symbols, 315 rows total would change on APPLY.
- step7-apply (283086441) is `disabled_manually` and has never run - no evidence exists, and none can exist while disabled.

### riseoftheclaw-weekly-backtest (50576927733)
- Real weekly backtest: 27 strategies over 5y, 99 symbols loaded, 4 promoted / 21 eliminated / 2 testing,
  then FTP deployment of `backtest_rankings.json` + `backtest_detail.json` to both findtorontoevents.ca and the
  second host (`Deployed 2 files` each). The job does no git push - deployment is FTP only.
- Caveats: `RuntimeWarning: divide by zero encountered in divide` / `invalid value encountered in divide` from
  `backtest_engine.py` (lines 339/353/432/496/550/551) - the guards use `np.where`, so results survive but NaN
  rows are silently produced; and the promoted set has Sharpe 0.25-0.27, i.e. promotion is driven by win rate,
  not risk-adjusted return. The most recent run of this workflow (51676290601, push event) failed and its log
  is no longer retrievable.

### robust-edge-miner (51873319078)
- Ran and produced `cells_tested=100 cohort_n=4000 robust=6 known=[] new=6`, uploaded artifact 17881604123.
- Artifact-only: no commit or push in the log, so the corpus has no git-visible record of the scan; the numbers
  live only in the artifact and the log. Nothing failed, but the row's evidence dies with artifact retention.

### rsi5070-forward-snapshot (51917171919)
- Real snapshot: 454 honest intrabar trades, net PF 1.067 but CI lower bound 0.8835 - below the promotion bar
  (`net CI-LB>1.15 AND n_eff>=80 AND n>=150`), and the workflow itself labels it `CONDITIONAL TRACKING EXCEPTION -
  forward-shadow only, NEVER sized`. Green badge = ran and pushed; not a promotion.
- Push was rejected first (`hint: Updates were rejected because the remote contains work that you do not have locally`),
  then `Rebased onto origin/main - retrying push immediately` and `Pushed successfully on attempt 2` (`43b096f49`).
- Remote also reported: `GitHub found 2 vulnerabilities on ... default branch (2 high)` (Dependabot) - not investigated here.

### runner-smoke-test (51676370774)
- No scheduled run since 2026-12-08 (48180267447 workflow_dispatch success). Every later run is a push-triggered
  failure at sha `eea0ecd2` (2026-12-24 22:13), and the logs for those runs are gone (`log not found`).
  The badge cannot be substantiated either way; treat as red until a fresh dispatch is run.

## State of the queue (refreshed this tick)
- Open PRs: #2803 (funding-arb 8h normalize), #2802 (quant-auditor placeholder audit). #2801 is no longer open.
- Open issues: #2795 (CI failure digest), #2757 (DB_PASS_* rotation), #2741 (torontoevent.net unreachable).

## Not done
- No meta.json/index promotion this tick (batch record only, same convention as batches 78-83);
  no workflow change, no PR, no issue comment, no merge.
- Next tick continues after `runner-smoke-test` (`runner-smoke-test-linux`).
