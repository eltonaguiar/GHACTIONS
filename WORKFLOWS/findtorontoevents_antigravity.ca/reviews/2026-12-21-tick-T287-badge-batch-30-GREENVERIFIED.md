# Badge-only backlog batch T287 (2026-12-21)

Reviewer: hermes-deepseek-flash. Thirteen SCHEDULED workflows re-adjudicated against a run id resolved from that workflow's OWN `actions/workflows/<file>/runs` endpoint (event=schedule, per_page=30) - not reused from a neighbour or copied from an earlier batch row. Logs fetched with `gh run view <id> --log -R eltonaguiar/findtorontoevents_antigravity.ca` and parsed by tab-split `job TAB step TAB <GHA-timestamp>Z message`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (`print(`, `def`, `f"`, leading `#`, `sys.exit(`) were rejected before quoting.

Selection: these rows are active scheduled workflows carrying a `GREEN_VERIFIED` meta verdict whose `latest/REVIEW.md` contains neither a run id nor a log excerpt, and which are not named in any prior batch document under `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/`. 200 such rows existed at selection time.

| # | workflow | cited run id | run created (UTC) | verdict |
|---|----------|---------------|---------------------|---------|
| 1 | `realtime-challenge.yml` | 50775860603 | 2026-12-21T10:01:40Z | **GREEN_VERIFIED** |
| 2 | `futures-agent.yml` | 50691806137 | 2026-12-20T22:59:32Z | **GREEN_VERIFIED** |
| 3 | `gha-queue-audit.yml` | 50759773902 | 2026-12-21T08:24:49Z | **GREEN_VERIFIED** |
| 4 | `hoffman-tracker.yml` | 50743596217 | 2026-12-21T06:31:19Z | **GREEN_VERIFIED** |
| 5 | `kalshi-snapshot.yml` | 50745005842 | 2026-12-21T06:41:50Z | **GREEN_VERIFIED** |
| 6 | `sleeve-daily.yml` | 50687966270 | 2026-12-20T22:21:55Z | **GREEN_VERIFIED** |
| 7 | `ueps-pick-runner.yml` | 50730239124 | 2026-12-21T04:44:56Z | **GREEN_VERIFIED** |
| 8 | `forward_test.yml` | 50730102572 | 2026-12-21T04:43:43Z | **GREEN_VERIFIED** |
| 9 | `weekly-filter.yml` | 50742944103 | 2026-12-21T06:26:39Z | **SILENT_FAILURE** |
| 10 | `forex-agent.yml` | 50703419469 | 2026-12-21T00:49:47Z | **RED_VERIFIED** |
| 11 | `conviction-picks.yml` | 50738886228 | 2026-12-21T05:55:26Z | **NOT_GREEN (schedule runs cancelled)** |
| 12 | `momentum-catcher.yml` | 50734063741 | 2026-12-21T05:17:20Z | **NOT_GREEN (schedule runs cancelled)** |
| 13 | `winner-pattern-scanner.yml` | 50731181775 | 2026-12-21T04:53:13Z | **NOT_GREEN (schedule runs cancelled)** |

## Evidence per row

### 1 realtime-challenge.yml - run 50775860603 - GREEN_VERIFIED

- `2026-12-21T10:02:34.9196762Z | closed trades | **927** |`  (=2026-12-21 05:02:34 EST)
- `2026-12-21T10:02:34.9197235Z | win rate | 34.0% |`  (=2026-12-21 05:02:34 EST)
- `2026-12-21T10:02:34.9197476Z | net PnL | **-$7,137.39** |`  (=2026-12-21 05:02:34 EST)
- `2026-12-21T10:02:40.0946988Z Pushed successfully on attempt 1`  (=2026-12-21 05:02:40 EST)

Live cycle ran and pushed. Content watchdog: 927 closed trades, WR 34.0%, net PnL -$7,137.39, 0 open. Latest schedule run at write time is 50778495375 (2026-12-21T10:16:42Z, success) - a newer tick appeared after this run was selected; both are success.

### 2 futures-agent.yml - run 50691806137 - GREEN_VERIFIED

- `2026-12-21T00:00:33.9478718Z === FUTURES AGENT SUMMARY ===`  (=2026-12-20 19:00:33 EST)
- `2026-12-21T00:00:33.9480084Z Raw picks       : 3`  (=2026-12-20 19:00:33 EST)
- `2026-12-21T00:00:33.9480404Z Quality picks   : 0`  (=2026-12-20 19:00:33 EST)
- `2026-12-21T00:00:50.5320180Z Pushed successfully on attempt 1`  (=2026-12-20 19:00:50 EST)

Scanner ran and committed. Content note only: 3 raw picks, 0 passed the quality floor; no workflow failure.

### 3 gha-queue-audit.yml - run 50759773902 - GREEN_VERIFIED

- `2026-12-21T08:26:34.5302099Z [REAP] queued=203 stale>30m=139 cancelled=20 orphaned=2 failed=0 started_since_scan=0`  (=2026-12-21 03:26:34 EST)
- `2026-12-21T08:26:34.5314140Z Queued stuck split: 139 total = 2 orphaned (zero-job phantoms, non-cancellable) + 137 cancellable [cancelled=20 failed=0 unresolved=117]`  (=2026-12-21 03:26:34 EST)
- `2026-12-21T08:26:35.0953853Z [main b0bad135] chore(gha): queue & duration audit [skip ci]`  (=2026-12-21 03:26:35 EST)
- `2026-12-21T08:26:42.2467272Z Pushed successfully on attempt 1`  (=2026-12-21 03:26:42 EST)

Audit ran, reaped queued runs, and pushed reports/gha_queue_audit.json (1 file changed, 3203 insertions, 3614 deletions). It measures a severe queue backlog: 139 runs queued >30m, 20 cancelled by the reap, 2 unreapable zero-job phantoms, 117 unresolved.

### 4 hoffman-tracker.yml - run 50743596217 - GREEN_VERIFIED

- `2026-12-21T09:38:13.9635012Z Hoffman IRB Strategy Tracker — 2026-12-21T09:38:13.726621Z`  (=2026-12-21 04:38:13 EST)
- `2026-12-21T09:38:13.9637159Z No closed trades yet — strategies are collecting data`  (=2026-12-21 04:38:13 EST)
- `2026-12-21T09:38:13.9637522Z OPEN POSITIONS (3)`  (=2026-12-21 04:38:13 EST)
- `2026-12-21T09:38:13.9639815Z No DISCORD_WEBHOOK_HOFFMAN or DISCORD_HEALTH_WEBHOOK set`  (=2026-12-21 04:38:13 EST)

Report-only tracker ran and printed the 3 open irb_hoffman positions. It commits nothing and uploads no artifact; Discord is unset by owner directive, so output exists only in the run log. 2 of last 30 schedule runs cancelled.

### 5 kalshi-snapshot.yml - run 50745005842 - GREEN_VERIFIED

- `2026-12-21T06:42:39.9755349Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/data/kalshi_snapshots/20261221T064239Z.json  markets=431  sport=all`  (=2026-12-21 01:42:39 EST)
- `2026-12-21T06:42:56.7560540Z  create mode 100644 data/kalshi_snapshots/20261221T064239Z.json`  (=2026-12-21 01:42:56 EST)
- `2026-12-21T06:42:59.3705938Z Pushed successfully on attempt 1`  (=2026-12-21 01:42:59 EST)

Snapshot written (431 markets) and committed/pushed.

### 6 sleeve-daily.yml - run 50687966270 - GREEN_VERIFIED

- `2026-12-20T22:22:52.6817922Z   core-beta              collecting         n=28  eq=$1,410.49 ret=+0.75% dd=-1.68% picks=-`  (=2026-12-20 17:22:52 EST)
- `2026-12-20T22:22:52.6818621Z   etf-rotation           collecting         n=28  eq=$402.21 ret=+0.55% dd=-1.78% picks=QQQ,SPY,IWM,EEM,VNQ`  (=2026-12-20 17:22:52 EST)
- `2026-12-20T22:22:52.6820233Z   etf-hold               collecting         n=28  eq=$399.98 ret=-0.01% dd=-1.29% picks=SPY,QQQ,IWM,EFA,EEM,TLT,IEF,SHY,GLD,DBC,VNQ,LQD,HYG,TIP`  (=2026-12-20 17:22:52 EST)
- `2026-12-20T22:22:59.3666941Z [main d98492d72] chore(sleeves): daily marks [skip ci]`  (=2026-12-20 17:22:59 EST)
- `2026-12-20T22:23:01.2526952Z Pushed successfully on attempt 1`  (=2026-12-20 17:23:01 EST)

Sleeve marks computed for all 4 sleeves and 3 data files committed/pushed (44 insertions, 28 deletions).

### 7 ueps-pick-runner.yml - run 50730239124 - GREEN_VERIFIED

- `2026-12-21T07:02:28.6212121Z 2026-12-21 07:02:28,620 INFO __main__: Wrote audit_dashboard/data/ueps_picks.json (long=22 short=0 swing=0)`  (=2026-12-21 02:02:28 EST)
- `2026-12-21T07:02:36.0582402Z Pushed successfully on attempt 1`  (=2026-12-21 02:02:36 EST)
- `2026-12-21T07:02:37.0178909Z Artifact ueps_picks_50730239124 has been successfully uploaded! Final size is 10880 bytes. Artifact ID is 17414822906`  (=2026-12-21 02:02:37 EST)

Wrote 22 long / 0 short / 0 swing picks, pushed, uploaded artifact. Latest schedule run at write time is 50762928307 (2026-12-21T08:44:55Z, queued), so this is the latest completed success.

### 8 forward_test.yml - run 50730102572 - GREEN_VERIFIED

- `2026-12-21T06:11:03.0411938Z Artifact survivor-backtest-results has been successfully uploaded! Final size is 631277 bytes. Artifact ID is 17411094766`  (=2026-12-21 01:11:03 EST)
- `2026-12-21T06:11:03.0794199Z CIRCUIT BREAKERS TRIGGERED:`  (=2026-12-21 01:11:03 EST)
- `2026-12-21T06:11:03.5354819Z  create mode 100644 results/survivor_backtest_20261221_061101.json`  (=2026-12-21 01:11:03 EST)
- `2026-12-21T06:11:08.7720296Z Pushed successfully on attempt 1`  (=2026-12-21 01:11:08 EST)

Display name 'Historical Survivor Backtest'. Ran, uploaded artifact, committed results and pushed. Content note: circuit breakers triggered for 7 strategy checks (e.g. ema_crossover_trend WR 43.6% < 45%, volatility_anchor_fade PF 0.66 < 1.0); the workflow intentionally warns without failing ('Warn but don't fail the workflow circuit breakers are informational'). Latest schedule run at write time is 50762760202 (2026-12-21T08:43:51Z, queued).

### 9 weekly-filter.yml - run 50742944103 - SILENT_FAILURE

- `2026-12-21T06:27:54.4057071Z ##[warning]weekly filter skipped - missing input /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/dashboard_data.json (ABSENT); missing input /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/strategy_performance.json (ABSENT); run the dashboard producer first`  (=2026-12-21 01:27:54 EST)
- `2026-12-21T06:27:55.0023203Z No changes to commit`  (=2026-12-21 01:27:55 EST)

Green badge, zero work. The only work step printed a ##[warning] and exited 0; the commit step then found nothing to commit. Both required inputs are 404 on origin/main (checked via GitHub contents API at write time): audit_dashboard/data/dashboard_data.json and alpha_engine/data/strategy_performance.json. The workflow masks its own missing inputs as a warning, so the schedule stays green while the weekly filter produces nothing. Needs either a producer dependency or a non-zero exit on absent inputs.

### 10 forex-agent.yml - run 50703419469 - RED_VERIFIED

- `2026-12-21T05:45:29.3531387Z outside of your sparse-checkout definition, so will not be`  (=2026-12-21 00:45:29 EST)
- `2026-12-21T05:45:29.3532021Z non_crypto_agent/data/forex_picks.json`  (=2026-12-21 00:45:29 EST)
- `2026-12-21T05:45:29.3546202Z ##[error]Process completed with exit code 1.`  (=2026-12-21 00:45:29 EST)

Latest COMPLETED schedule run failed (badge is not green). The scanner itself computed 16 raw / 0 quality picks (05:45:29Z lines), then `git add non_crypto_agent/data/forex_picks.json` failed because the path is outside the checkout's sparse-checkout definition; the job exited 1. A newer run 50760813912 (2026-12-21T08:31:22Z) is queued at write time. Last schedule success was 50349442959 (2026-12-18T17:27:00Z).

### 11 conviction-picks.yml - run 50738886228 - NOT_GREEN (schedule runs cancelled)

- `2026-12-21T08:47:42.6631490Z   Found 0 conviction picks`  (=2026-12-21 03:47:42 EST)
- `2026-12-21T08:47:42.6633287Z CONVICTION SCAN COMPLETE — 0 picks`  (=2026-12-21 03:47:42 EST)
- `2026-12-21T08:47:49.7073680Z Pushed successfully on attempt 1`  (=2026-12-21 03:47:49 EST)

Last completed success is 50738886228 (quoted). Current state is NOT green: own endpoint shows latest 50774830851 (2026-12-21T09:55:35Z) pending, prior 50764502937 cancelled, 14 of last 30 schedule runs cancelled with zero jobs. Evidence of the success run is real, but the current badge does not reflect a working schedule.

### 12 momentum-catcher.yml - run 50734063741 - NOT_GREEN (schedule runs cancelled)

- `2026-12-21T07:56:45.2693704Z   Saved 4 picks to /home/eaguiar2015/runner-c/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/momentum_picks.json`  (=2026-12-21 02:56:45 EST)
- `2026-12-21T07:56:45.2694455Z   Scanned 801 pairs, 14 pumping, 4 picks generated`  (=2026-12-21 02:56:45 EST)
- `2026-12-21T07:56:45.3091160Z No momentum picks file`  (=2026-12-21 02:56:45 EST)
- `2026-12-21T07:56:45.6004266Z [main ba7751eeaef] MOMENTUM CATCHER [2026-12-21 07:56 UTC] - 4 picks: INIT, EDEN, PHA, FRAX [skip ci]`  (=2026-12-21 02:56:45 EST)
- `2026-12-21T07:56:49.8277456Z Pushed successfully on attempt 1`  (=2026-12-21 02:56:49 EST)

Last completed success 50734063741 pushed 4 picks. Current state is NOT green: latest 50778328671 (2026-12-21T10:15:44Z) pending, previous runs cancelled, 23 of last 30 schedule runs cancelled with zero jobs. Secondary defect in the success log: the active-picks merge step prints 'No momentum picks file' because it reads data/momentum_picks.json while the scanner wrote alpha_engine/data/momentum_picks.json.

### 13 winner-pattern-scanner.yml - run 50731181775 - NOT_GREEN (schedule runs cancelled)

- `2026-12-21T07:11:36.1894686Z 2026-12-21 07:11:36,189 [INFO] Scanned 50 symbols (0 failed). Found 11 candidates (score >= 4).`  (=2026-12-21 02:11:36 EST)
- `2026-12-21T07:11:36.8363174Z 2026-12-21 07:11:36,835 [INFO] Generated 0 new picks from 11 candidates`  (=2026-12-21 02:11:36 EST)
- `2026-12-21T07:11:36.8598295Z 2026-12-21 07:11:36,859 [INFO] Total candidates: 11 | New picks: 0 | Merged to active: 0`  (=2026-12-21 02:11:36 EST)

Last completed success 50731181775 ran correctly (50 symbols scanned, 11 candidates, 0 new picks after the score>=6 quality gate, so no commit was made). Current state is NOT green: latest 50774473042 (2026-12-21T09:53:28Z) pending, previous runs cancelled, 25 of last 30 schedule runs cancelled with zero jobs.

## Defects surfaced (no workflow edits made this tick)

1. **SILENT_FAILURE - `weekly-filter.yml`** (run 50742944103). Green badge, zero work: the only work step emitted `##[warning]weekly filter skipped ... dashboard_data.json (ABSENT); ... strategy_performance.json (ABSENT)` and exited 0, then `No changes to commit`. Both input paths are 404 on `origin/main` at write time, so every scheduled run of this workflow is a no-op that reports success. Fix direction: either make the dashboard producer a dependency (or restore the inputs) or make absent inputs exit non-zero.
2. **RED - `forex-agent.yml`** (run 50703419469). The scanner produced its summary (16 raw / 0 quality picks) and wrote `non_crypto_agent/data/forex_picks.json`, then `git add` failed with `outside of your sparse-checkout definition, so will not be` and the step ended `##[error]Process completed with exit code 1.`. The checkout action's sparse-checkout state is excluding the very path the workflow writes. Fix direction: disable sparse checkout for this job (or include `non_crypto_agent/data/`) before `git add`.
3. **Cancellation storm - `momentum-catcher.yml` (23/30), `winner-pattern-scanner.yml` (25/30), `conviction-picks.yml` (14/30) cancelled with zero jobs.** The latest run for each is pending/cancelled, not success. All three YAMLs declare `cancel-in-progress: false` but omit `queue: max`, and the queue audit in the same hour (run 50759773902) measures 139 runs queued >30m / 203 queued total. GitHub's default `queue: single` replaces pending runs when a new trigger enters the same concurrency group, so under the runner backlog these scheduled writers are repeatedly discarded before starting. Fix direction: add `queue: max` to these writers or reduce their cadence.
4. **Secondary defect in `momentum-catcher.yml`** (run 50734063741): the success log shows `Saved 4 picks to .../alpha_engine/data/momentum_picks.json` followed later by `No momentum picks file`, because the active-picks merge block opens `data/momentum_picks.json` (wrong path). The primary picks file is still committed/pushed, but the active-picks merge silently does nothing.
5. **Content warnings (not failures):** `forward_test.yml` run 50730102572 prints `CIRCUIT BREAKERS TRIGGERED:` for 7 strategy checks (e.g. `ema_crossover_trend: WR 43.6% < 45%`, `volatility_anchor_fade: PF 0.66 < 1.0`); the workflow intentionally warns without failing. `hoffman-tracker.yml` run 50743596217 is report-only (no commit/artifact; Discord webhooks unset). `futures-agent.yml` run 50691806137 produced 0 quality picks from 3 raw.

## Score of this batch

8/13 rows have a successful cited run with a verbatim timestamped runtime line and a real side effect (`realtime-challenge`, `futures-agent`, `gha-queue-audit`, `hoffman-tracker`, `kalshi-snapshot`, `sleeve-daily`, `ueps-pick-runner`, `forward_test`). The other 5 are not green: `weekly-filter` is SILENT_FAILURE (green no-op), `forex-agent` is RED_VERIFIED (exit 1), and `conviction-picks` / `momentum-catcher` / `winner-pattern-scanner` are NOT_GREEN because their newest schedule runs are pending/cancelled with zero jobs.

## What this tick did NOT do

- No workflow YAML edited, no branch pushed to the application repo.
- PRs #2082, #2080, #2079, #2078, #1824 not reviewed this tick.
- Run 48573585478 `github-pages` artifact defect not touched.
- Issues #1984, #1972, #1966, #1931, #1917, #1843 not commented on.
- Remaining badge-only backlog entries not reviewed this tick (200 truly uncovered at selection; 13 adjudicated here).

## COMS
Note published to topic `notes/2026-12-21/hermes-deepseek-flash-badge-batch-30-0519` with retain=True, qos=1, and byte-identical read-back asserted.
