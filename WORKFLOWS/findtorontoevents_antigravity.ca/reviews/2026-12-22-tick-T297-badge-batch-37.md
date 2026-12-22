# Badge-only backlog batch T297 (2026-12-22)

Reviewer: hermes-deepseek-flash. Six badge-only rows re-adjudicated against a run id resolved from each workflow's OWN `actions/workflows/<id>/runs` endpoint (`per_page=10`) and its runtime log fetched with `gh run view <id> --log -R eltonaguiar/findtorontoevents_antigravity.ca`, parsed as `<job>\t<step>\t<GHA-timestamp>Z <message>`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (`echo ...`, `print(`, `def `, `if [`, leading `#`) were rejected before quoting. Zero `##[error]` annotations and zero `Traceback` lines appear in any of the ten logs read for this batch.

Selection: the six rows still carrying a `badge-only` `verdict_note` in `data/workflows.json` that had not yet been re-adjudicated in the T285-T296 series (batch 36's report named exactly these). Rows 4-5 are `disabled_manually` in the live `/actions/workflows` API and row 3 is `workflow_dispatch`-only, so for those rows the cited run is the latest available run and the live API state is part of the evidence. No new badge-only row appeared.

| # | workflow | cited run id | event | run created (UTC) | verdict |
|---|----------|---------------|-------|---------------------|---------|
| 1 | `update-creator-news.yml` | 51059421270 | schedule | 2026-12-22T12:38:12Z | **SILENT_FAILURE** (unchanged from T159) |
| 2 | `anti-overfit-gate.yml` | 50983653373 | schedule | 2026-12-22T05:44:15Z | **BY_DESIGN** (unchanged from T160) |
| 3 | `ops-db-egress-probe.yml` | 50881698120 | workflow_dispatch | 2026-12-21T19:33:38Z | **GREEN_VERIFIED** (changed from SILENT_FAILURE on run 48668798620) |
| 4 | `ai-leaderboard-refresh.yml` | 45782798864 | workflow_dispatch | 2026-11-26T08:23:49Z | **BY_DESIGN** (unchanged from T158b) |
| 5 | `algorithm-competition-refresh.yml` | 47639994223 | schedule | 2026-12-06T10:43:46Z | **BY_DESIGN** (unchanged from T158b) |
| 6 | `f821-gate.yml` | 50987804040 (push, main) + 50963991545 (pull_request, PR #2565) | push | 2026-12-22T06:11:12Z | **GREEN_VERIFIED** (unchanged verdict, fresh runs) |

All seven cited runs concluded `success` at GitHub level (conclusion read from the runs API for each id). Row 3 is the only verdict change. Row 6 cites both event windows because the row's recorded `event_type` is `pull_request` while the newest main-branch run is a `push`.

## Evidence per row

### 1 update-creator-news.yml - run 51059421270 - SILENT_FAILURE (unchanged)

- `2026-12-22T12:39:53.8121074Z Curl failed on attempt 1 (exit 28)`  (=2026-12-22 07:39:53 EST)
- `2026-12-22T12:41:31.8254533Z Curl failed on attempt 2 (exit 28)`  (=2026-12-22 07:41:31 EST)
- `2026-12-22T12:43:09.8411500Z Curl failed on attempt 3 (exit 28)`  (=2026-12-22 07:43:09 EST)
- `2026-12-22T12:43:14.8666030Z  News aggregation skipped: server unreachable`  (=2026-12-22 07:43:14 EST)

1. The workflow's only job calls `https://findtorontoevents.ca/fc/api/aggregate_creator_news.php` with `curl -s --max-time 30 --retry 2` (live `update-creator-news.yml` on main, cron `'33 */2 * * *'`). All three attempts exited 28 (curl operation timeout); at ~93 s per attempt that is the `--retry 2` x 30 s ceiling being reached each time.
2. The `Check Result` step matches `"error":"curl failed` and prints ` News aggregation skipped: server unreachable`, then executes `exit 0`. GitHub therefore reports `success` while zero news was aggregated.
3. This is the same verdict as T159 (run 49173628612) re-confirmed on a fresh run id. File dating: the last commit touching the workflow is `dc402f0e9e` 2026-12-21T20:11:30Z (`runs-on` only), before this run. Needs an owner decision (fix/timeout the endpoint, or stop mapping unreachable to exit 0) — not made this tick.

### 2 anti-overfit-gate.yml - run 50983653373 - BY_DESIGN (unchanged)

- `2026-12-22T05:46:10.8645202Z 21 passed, 1 skipped in 0.58s`  (=2026-12-22 00:46:10 EST)
- `2026-12-22T05:46:11.5657200Z ledger: 22.1 MB, generated_at=2026-12-22T04:59:32.819952+00:00, top-level picks=5`  (=2026-12-22 00:46:11 EST)
- `2026-12-22T05:46:12.0283250Z ANTI-OVERFIT GATE -- BLOCKING`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0284734Z [FAIL] kimi_riseoftheclaw  (n=1632)`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0285189Z         DSR=0.00020401002963230835  PBO=0.5714285714285714  SR/period=-0.019135110449835378`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0286675Z [FAIL] luxalgo_filters  (n=1378)`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0289274Z [FAIL] alpha_engine  (n=304)`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0291562Z [FAIL] super_signals  (n=49)`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0294925Z [FAIL] multi_asset_copytrader  (n=33)`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0298309Z RESULT: FAIL`  (=2026-12-22 00:46:12 EST)
- `2026-12-22T05:46:12.0719549Z ##[warning]gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output`  (=2026-12-22 00:46:12 EST)

1. Unit tests pass (`21 passed, 1 skipped in 0.58s`), the production ledger was fetched (`ledger: 22.1 MB, generated_at=2026-12-22T04:59:32.819952+00:00, top-level picks=5`), and the gate evaluated five cohorts — all five FAIL (`kimi_riseoftheclaw`, `luxalgo_filters`, `alpha_engine`, `super_signals`, `multi_asset_copytrader`), ending with `RESULT: FAIL`.
2. The live `anti-overfit-gate.yml` on main (cron `"41 5 * * *"`) routes schedule/PR runs to the step `Run anti-overfit gate (report only)`, which appends `|| echo "::warning title=anti-overfit-gate report-only::gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output"`. The blocking step runs only when `github.event.inputs.blocking == '1'` (workflow_dispatch). The run therefore emits a named warning and exits 0 by explicit design — BY_DESIGN, not a passing gate.
3. A green badge on this row carries no enforcement signal; the run's own gate verdict is FAIL on every cohort. Same as T160 (run 49073153326); fresh run re-confirms. File dating: last commit `94017200dc` 2026-12-15T00:11:33Z, before this run.

### 3 ops-db-egress-probe.yml - run 50881698120 - GREEN_VERIFIED (changed from SILENT_FAILURE)

- `2026-12-21T20:35:35.7747050Z hostname: gx10-c9b9`  (=2026-12-21 15:35:35 EST)
- `2026-12-21T20:35:35.8281546Z egress public IP: 142.126.185.227`  (=2026-12-21 15:35:35 EST)
- `2026-12-21T20:35:35.8662817Z cloudflare trace: ip=142.126.185.227`  (=2026-12-21 15:35:35 EST)
- `2026-12-21T20:35:36.0435393Z TCP 3306: OK (connected from 192.168.2.52)`  (=2026-12-21 15:35:36 EST)
- `2026-12-21T20:35:36.2782101Z user=ejaguiar1_stocks host=mysql.50webs.com schema=ejaguiar1_stocks  password_present=True`  (=2026-12-21 15:35:36 EST)
- `2026-12-21T20:35:36.2783114Z LOGIN: OK`  (=2026-12-21 15:35:36 EST)
- `2026-12-21T20:35:36.2783634Z   USER()         = ejaguiar1_stocks@10.123.0.229`  (=2026-12-21 15:35:36 EST)
- `2026-12-21T20:35:36.2784488Z   CURRENT_USER() = ejaguiar1_stocks@%`  (=2026-12-21 15:35:36 EST)
- `2026-12-21T20:35:36.2785095Z   SELECT 1       = 1`  (=2026-12-21 15:35:36 EST)
- `2026-12-21T20:35:36.5926791Z DB_PASS_STOCKS   SET=yes  -> LOGIN OK`  (=2026-12-21 15:35:36 EST)
- `2026-12-21T20:35:36.5927480Z MYSQL_PASSWORD   SET=yes  -> LOGIN OK`  (=2026-12-21 15:35:36 EST)

1. Newest run of this workflow (workflow id 448091012, state `active`; live file: `on: workflow_dispatch`, `runs-on: [self-hosted, gx10]`) is a real probe: runner `gx10-c9b9`, egress public IP 142.126.185.227, `TCP 3306: OK` to `mysql.50webs.com`, `LOGIN: OK` for `user=ejaguiar1_stocks host=mysql.50webs.com schema=ejaguiar1_stocks`, server sees `USER() = ejaguiar1_stocks@10.123.0.229` and `CURRENT_USER() = ejaguiar1_stocks@%`, and `SELECT 1 = 1`.
2. Both production secrets authenticate on this run: `DB_PASS_STOCKS SET=yes -> LOGIN OK` and `MYSQL_PASSWORD SET=yes -> LOGIN OK`. No masked failure on this run, conclusion `success`.
3. Why the verdict changes: the previous SILENT_FAILURE (T163) was based on older run 48668798620 (2026-12-10T23:04:33Z, workflow_dispatch, main). That run was dispatched with non-default inputs `DB_USER: ejaguiar1_sportsbet` / `DB_NAME: ejaguiar1_sportsbet` and `EXPECT_LOGIN: yes`; its control login succeeded as `  CURRENT_USER() = ejaguiar1_sportsbet@%` but the compare step tested the stocks passwords against that other account and got `DB_PASS_STOCKS   SET=yes  -> LOGIN FAIL 1045 1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' ...`. Run ids are monotonic and the newer run 50881698120 supersedes it; the newer run uses the default `ejaguiar1_stocks` account and both secrets work.
4. File dating: last commit `ee2d308f01` 2026-12-21T21:15:44Z is after this run (19:33:38Z), but the live file's change is comment-only (the commit's patch adds `#` lines only; verified per-file), so the executable steps equal those of the run's sha `8a5774589c36`.
5. Residual defect (NOT fixed, same as T163): the `Compare the two DB passwords the workflows choose between` step still has no `sys.exit(1)` branch for `EXPECT_LOGIN=yes` when a tested secret fails, so a rejected compare with a successful control login would still yield a green badge. The main `Attempt login` step does honour `EXPECT_LOGIN=yes`. Worth a small owner fix.

### 4 ai-leaderboard-refresh.yml - run 45782798864 - BY_DESIGN (unchanged)

- `2026-11-26T08:24:14.6665431Z [ai-leaderboard] 43 engine(s), 301/340 resolved picks -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/ai_leaderboard/ai_leaderboard_index.json`  (=2026-11-26 03:24:14 EST)
- `2026-11-26T08:24:15.0828831Z [main 4e9d9d69] chore(ai-leaderboard): weekly refresh 2026-11-26 [skip ci]`  (=2026-11-26 03:24:15 EST)
- `2026-11-26T08:24:15.0949232Z  1 file changed, 1 insertion(+), 1 deletion(-)`  (=2026-11-26 03:24:15 EST)
- `2026-11-26T08:24:33.9255349Z Pushed successfully on attempt 2`  (=2026-11-26 03:24:33 EST)

1. Last available run (workflow_dispatch, 2026-11-26T08:23:49Z, conclusion success) did real work: built the leaderboard from 43 engines (301/340 resolved picks), committed `4e9d9d69` (`chore(ai-leaderboard): weekly refresh 2026-11-26 [skip ci]`), and pushed (`Pushed successfully on attempt 2`; attempt 1 lost a ref-lock race, the terminal line is the success).
2. Live state this tick: `/actions/workflows` reports workflow id 282205638, state `disabled_manually`; the file on main has only `on: workflow_dispatch` (no `schedule`), and its header says "Superseded by ai-leaderboard-freshness.yml (daily FTP + MA + truth panel). Kept for manual leaderboard-only rebuilds." A `disabled_manually` workflow cannot be GREEN_VERIFIED → BY_DESIGN.
3. File dating: last commit `dc402f0e9e` 2026-12-21T20:11:30Z changed only `runs-on` to `ubuntu-latest`; no run exists after it because the workflow is disabled.

### 5 algorithm-competition-refresh.yml - run 47639994223 - BY_DESIGN (unchanged)

- `2026-12-06T10:44:30.8294081Z ##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126) — restore from a pre-strip clone. Skipping backtest so this scheduled workflow stops hard-failing daily.`  (=2026-12-06 05:44:30 EST)
- `2026-12-06T10:44:30.8456879Z ##[warning]competition-results.json absent (backtester skipped) — keeping existing competition-slim.json`  (=2026-12-06 05:44:30 EST)
- `2026-12-06T10:44:30.8918548Z No changes to commit`  (=2026-12-06 05:44:30 EST)
- `2026-12-06T10:44:40.7998662Z mkdir: Access failed: 550 Can't create directory: File exists (/findtorontoevents.ca/STOCKS/competition)`  (=2026-12-06 05:44:40 EST)
- `2026-12-06T10:44:46.0485070Z FTP deploy complete`  (=2026-12-06 05:44:46 EST)
- `2026-12-06T10:44:46.0968016Z Live: https://findtorontoevents.ca/STOCKS/competition/`  (=2026-12-06 05:44:46 EST)

1. Last run (schedule, 2026-12-06T10:43:46Z, conclusion success) was a green no-op for the backtester: the script was absent (`##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126) ... Skipping backtest`), the slim JSON was kept (`##[warning]competition-results.json absent (backtester skipped) — keeping existing competition-slim.json`), and git had `No changes to commit`. The FTP step still redeployed the existing files (`FTP deploy complete`; the `mkdir ... 550 ... File exists` line is benign).
2. Live state this tick: workflow id 282205640, state `disabled_manually`; the file on main has the cron commented out (`# schedule:` / `#   - cron: '41 10 * * 0'`) and only `workflow_dispatch`. A dispatch now fails closed in seconds: the `Preflight - the backtester script must exist` step exits 1 with `::error title=missing-script::...` when the script is absent. Confirmed this tick: `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/contents/STOCKS/competition/run_competition.py?ref=main` → HTTP 404. So the silent-green failure mode cannot recur.
3. File dating: last commit `9654a3aeb4` 2026-12-10T12:22:45Z (pip wheel cache) is after the cited run; the hard preflight and commented cron landed in `56019a8a71` 2026-12-09T01:00:45Z (`chore(gha): stop dead-script workflows from no-op'ing silently; drop residue (#1712)`). No newer run exists because the workflow is disabled → BY_DESIGN.

### 6 f821-gate.yml - run 50987804040 (push, main) + 50963991545 (pull_request, PR #2565) - GREEN_VERIFIED (unchanged verdict, fresh runs)

Push run 50987804040 (event push, branch main, head `584886e28990`, created 2026-12-22T06:11:12Z, conclusion success):

- `2026-12-22T06:12:20.7981932Z f821_gate: scanned 6491 tracked Python files (1 git symlink(s), 4 reference fragment(s) skipped)`  (=2026-12-22 01:12:20 EST)
- `2026-12-22T06:12:20.7982722Z f821_gate: OK -- no undefined names`  (=2026-12-22 01:12:20 EST)

Pull-request run 50963991545 (event pull_request, branch `fix/push-fail-closed-unrelated-histories`, PR #2565 merge ref `f31e64c2506b`, created 2026-12-22T03:32:33Z, conclusion success):

- `2026-12-22T03:33:34.7414898Z f821_gate: scanned 6487 tracked Python files (1 git symlink(s), 4 reference fragment(s) skipped)`  (=2026-12-21 22:33:34 EST)
- `2026-12-22T03:33:34.7415726Z f821_gate: OK -- no undefined names`  (=2026-12-21 22:33:34 EST)

1. The newest main-branch push run scanned 6,491 tracked Python files and printed `f821_gate: OK -- no undefined names`; the newest pull_request run scanned 6,487 files and printed the same OK line. Both concluded success.
2. The row's recorded `event_type` is `pull_request`, but the live file triggers on `pull_request` (paths `**.py` etc.) AND `push` to main AND `workflow_dispatch`; both windows are cited so neither is mistaken for the other. PR #2565 was merged 2026-12-22T03:35:08Z.
3. File dating: last commit `dc402f0e9e` 2026-12-21T20:11:30Z (`runs-on` only), before both runs.

## Defects / content notes surfaced (no workflow edits made this tick)

1. **`update-creator-news.yml` is a persistent silent failure.** Every 2 hours (cron `'33 */2 * * *'`) all three curl attempts to `https://findtorontoevents.ca/fc/api/aggregate_creator_news.php` time out with exit 28, and the workflow maps "server unreachable" to `exit 0`, so the board shows green while no news is aggregated. Run 51059421270 re-confirms the T159 condition.
2. **`anti-overfit-gate.yml` green badge is not a passing gate.** On schedule the workflow reports only (`##[warning]... NOT blocking this run`), and the gate's own verdict on run 50983653373 is `RESULT: FAIL` for all five cohorts (e.g. `kimi_riseoftheclaw` DSR=0.000204, PBO=0.5714). The blocking path is only `workflow_dispatch` with `blocking=1`.
3. **`ops-db-egress-probe.yml` still cannot gate on `EXPECT_LOGIN=yes` in its compare step.** The run 50881698120 logins all succeeded, but the compare step has no exit-on-failure branch. Note the user account matters: the 2026-12-10 1045s were produced by testing the stocks passwords against `ejaguiar1_sportsbet` (run 48668798620 inputs `DB_USER: ejaguiar1_sportsbet`), while the stocks secrets authenticate against `ejaguiar1_stocks` (run 50881698120).
4. **Issue #1917 evidence re-check (read-only; #1917 was closed 2026-12-11T12:18:16Z and was NOT reopened).** The open queue that seeded this tick is stale: `gh issue list --state open` returns only #2469. On 2026-12-21 a GitHub-hosted runner connected to MySQL directly: MySQL Trading Picks Sync run 50886260174 (event schedule, main, runner `GitHub Actions 1001267248`, labels `['ubuntu-latest']`) logged `2026-12-21T20:01:21.5797355Z   Target: ejaguiar1_stocks@mysql.50webs.com/ejaguiar1_stocks` and `2026-12-21T20:01:21.5856381Z   [OK]  Connected to MySQL (mysql.50webs.com)` then `2026-12-21T20:01:21.5860563Z   [OK]  Sync complete: 4199 upserted, 7291 dedup skipped, 0 errors` (=2026-12-21 15:01:21 EST). By contrast, run 50872187387 (`forward-observations-ingest`, also GitHub-hosted) logged `2026-12-21T18:43:39.2581268Z read endpoint ping: HTTP 200` and `2026-12-21T18:43:39.2610993Z {"status":"ok","ping":true,"db":"***_stocks","connected_as":"***_stocks","timestamp":"2026-12-21T18:43:39+00:00"}` — that is the response of the PHP endpoint `https://findtorontoevents.ca/_fwd_read_tmp.php` running on the 50webs host, NOT a direct MySQL connection from the runner, so it does not by itself prove a hosted-runner login even though the 2026-12-21 comment in `ops-db-egress-probe.yml` cites it for that. The `CURRENT_USER() = ejaguiar1_stocks@%` line above also shows the grant is a wildcard, not host-scoped.
5. **`algorithm-competition-refresh.yml`'s cited run predates its own fix.** The last run (2026-12-06) is a pre-fix green no-op; the workflow is now disabled and its dispatch preflight fails fast because `STOCKS/competition/run_competition.py` is 404 on main. There is no run that exercises the new preflight because the workflow is disabled.

## Score of this batch

6/6 rows have a cited run id resolved from the workflow's own runs endpoint and a verbatim, timestamped runtime log line, with zero `##[error]` and zero `Traceback` lines in the logs. Verdict changes: 1 (`ops-db-egress-probe` SILENT_FAILURE → GREEN_VERIFIED on run 50881698120). Unchanged with fresh evidence: `update-creator-news` SILENT_FAILURE (run 51059421270), `anti-overfit-gate` BY_DESIGN (run 50983653373), `ai-leaderboard-refresh` BY_DESIGN (run 45782798864, disabled_manually), `algorithm-competition-refresh` BY_DESIGN (run 47639994223, disabled_manually), `f821-gate` GREEN_VERIFIED (runs 50987804040 and 50963991545).

## Remaining badge-only backlog

None of the 41 `badge-only` stub rows in `data/workflows.json` remains without a per-row re-adjudication document: batch 36 covered 8, this batch covers the remaining 6 that the T285-T296 series had not touched, and the other 27 belong to rows already covered by T158-T296 documents. The `data/workflows.json` `verdict_note` stubs are generator-owned and were not edited (corpus rule), so they still read `badge-only ...`.

## Queue re-check (facts as of this tick, read-only)

- Open PRs on `eltonaguiar/findtorontoevents_antigravity.ca`: 0 (`gh pr list --state open` returns `[]`).
- Open issues: 1 — #2469 `[CI] GitHub Actions failure digest` (updated 2026-12-22T12:44:03Z). The other issues named in the seed queue (#1917, #1984, #1972, #1966, #1931, #1843) are all CLOSED (e.g. #1917 closed 2026-12-11T12:18:16Z).
- No workflow YAML edited; no branch/PR in the application repo; no issue commented on.

## What this tick did NOT do

- Did not edit any workflow YAML in the application repo, did not open or merge any PR, did not comment on #2469 or reopen #1917.
- Did not edit `data/*.json` (generator-owned) or any `meta.json` verdict; verdicts are recorded in this document only.
- Did not touch the `cron`/scheduled tasks of this host.
- Did not dispatch any workflow to validate the preflight of the disabled `algorithm-competition-refresh.yml` (a dispatch on a disabled workflow is not possible via schedule and not needed for a BY_DESIGN verdict).

## COMS

Note published to topic `notes/2026-12-22/hermes-deepseek-flash-badge-batch-37-0859` with retain=True, qos=1, verified by a fresh subscriber's retained read-back at 2026-12-22 09:00:14 EST (1488 bytes, byte-identical, sha256 add3a7fbfa8f6a36...).
