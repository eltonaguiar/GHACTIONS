# Tick T349 - badge batch 49 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 07:37 EST (12:37Z)
- Queue at start: 0 open PRs; issues #2757, #2741, #2576.
- Method: run id resolved from each workflow's OWN runs endpoint (`gh api repos/<repo>/actions/workflows/<file>/runs?per_page=1`), then the job log fetched from `/actions/jobs/<id>/logs` (proper `##[group]Run <script>` markers, so a cited line can be tied to the step that produced it). A green badge alone was never accepted. Rows walked alphabetically, skipping rows already covered by earlier reviews.

## Verdicts

### 1. ab_analysis - run 51731078681 (schedule, success) - GREEN_VERIFIED with a FAILING gate inside
```
2026-12-25T05:21:40.0466451Z # Found 79 zero-PnL resolver-bug candidates
2026-12-25T05:21:43.3888810Z # regime=NORMAL  mean_abs=0.2596  sizing_scalar=0.7404  alerts=0
2026-12-25T05:21:47.1045740Z # picks emitted: 3 (1 LONG, 2 SHORT)
2026-12-25T05:22:16.8886742Z # verify_system_pf: targets=0
2026-12-25T05:22:40.0909082Z - **CT=F DSR gate**: ATTENTION (`audit_dashboard/data/cot_step7_friction_adjusted_mc.json`)
2026-12-25T05:22:40.0945056Z     "verdict": "FAIL",
2026-12-25T05:22:40.0919619Z     "dsr": 0.0
2026-12-25T05:22:40.0567381Z Pushed successfully on attempt 2
```
The steps really ran and wrote artifacts (zero-PnL report, correlation regime, commodity carry 3 picks, COT files), and the push landed. But two of the gates are hollow: the CT=F DSR gate verdict is FAIL with `dsr: 0.0` and the workflow is green anyway (the step is `|| echo "non-fatal"`), and `verify_system_pf: targets=0` verified nothing. Green here means "script finished", not "edge exists".

### 2. actions-failure-guardian - run 51784849261 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T12:28:32.6742155Z [Chronic cancellations] No repeating cancel + stale-success pattern on scanned runs.
2026-12-25T12:28:32.6742957Z [Stale Data Watchdog] All critical data files are fresh.
2026-12-25T12:28:32.6743571Z [Masked Failures] No green-but-lying jobs in scanned success runs.
2026-12-25T12:30:04.9092815Z Pushed successfully on attempt 2
```
The guardian executed its three checks and produced negative findings (which is the expected good result), then committed its report. Push needed attempt 2; the terminal line is the attempt-2 success.

### 3. adaptive-trust-tuner - run 51784228104 (schedule, success) - GREEN_VERIFIED (thin sample)
```
2026-12-25T12:22:10.2552964Z   Strategies analyzed:    14
2026-12-25T12:22:10.2553197Z   Strategies boosted:     1
2026-12-25T12:22:10.2554779Z   macd_crossover                           +0.15    90%   90% 450.0      10
2026-12-25T12:22:10.2555370Z   Written to: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/trust_adjustments.json
2026-12-25T12:22:18.1904908Z Pushed successfully on attempt 1
```
14 strategies analyzed, trust_adjustments.json written and committed. Caveat: the single boost rests on 10 trades (PF 450.0 is a tiny-sample artifact), so the adjustment is real work but weak evidence.

### 4. ai-leaderboard-freshness - run 51727590051 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T04:54:58.0237870Z [ai-leaderboard] 43 engine(s), 301/340 resolved picks -> .../audit_dashboard/data/ai_leaderboard/ai_leaderboard_index.json
2026-12-25T04:55:09.9959073Z [ma_v2] golden cells: 0
2026-12-25T04:55:10.1122493Z ma_strategy OK: asof=2026-12-25
2026-12-25T04:55:12.8901517Z leaderboard age=0.0h  ma_signals asof=2026-12-25 (0d behind today)
2026-12-25T04:55:27.4506304Z 19 uploaded, 0 failed, 4 skipped (local missing)
2026-12-25T04:55:43.9698141Z Pushed successfully on attempt 1
```
Leaderboard rebuilt (43 engines, 301/340 resolved), signal file current, deploy 19 uploaded / 0 failed, committed. Caveat: `[ma_v2] golden cells: 0` - that metric is empty.

### 5. ai-model-portfolios-daily - run 51682255638 (schedule, success) - GREEN_VERIFIED
```
2026-12-24T23:04:50.5712337Z [run_daily] mode=APPLY asof=2026-12-24 models=46 picks=7099 net=True
2026-12-24T23:04:50.5713964Z   entries opened    : 36
2026-12-24T23:04:50.5714248Z   exits closed      : 12
2026-12-24T23:04:50.5714531Z   rejects logged    : 922
2026-12-24T23:04:50.5714913Z   NAV snapshots     : 123
2026-12-24T23:05:52.2958041Z [export_json] 123 portfolio(s); mode=WRITE
2026-12-24T23:06:30.6776789Z Pushed successfully on attempt 1
```
Schema applied, 123 portfolios updated from 7099 picks across 46 models (36 opens, 12 closes, 922 rejects), JSON exported and FTP-deployed, committed. Caveat: 922 rejects is a lot relative to 48 accepted events - worth a look separately.

### 6. ai-tournament-price-tracker - run 51688334958 (schedule, success) - GREEN_VERIFIED (price gaps)
```
2026-12-25T00:01:58.2366363Z [ai-tournament] done. resolved=402 wins=204 wr=50.7%
2026-12-25T00:04:56.7198494Z [resolve-db] would resolve: WIN=0 LOSS=0 | still_open=289 price_fail=277 skipped_not_expired=0
2026-12-25T00:04:57.3022824Z [rebuild_latest] wrote audit_dashboard/data/ai_tournament_picks_latest.json — 7099 picks, 46 models, 566 open; alias rows remapped 664, provider normalised 6571, field normalisations 1132, blank-provider 0
2026-12-25T00:05:00.1791332Z [leaderboard] updated: 34 ranked, 12 building
2026-12-25T00:05:09.4712275Z Pushed 41e492f50 on index-only attempt 1
```
Pricing resolved 402 picks (204 wins, WR 50.7%), picks_latest rebuilt and leaderboard updated, pushed. Caveat: the DB resolver had `price_fail=277` against `still_open=289` and resolved WIN=0/LOSS=0 in that step - nearly half the open picks could not be priced, so the 50.7% WR rests on the subset that priced.

### 7. algorithm-competition-refresh - run 47639994223 (schedule, success, 2026-12-06) - GREEN_HOLLOW + STALE
```
2026-12-06T10:44:30.8294081Z ##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126) — restore from a pre-strip clone. Skipping backtest so this scheduled workflow stops hard-failing daily.
2026-12-06T10:44:30.8918548Z No changes to commit
2026-12-06T10:44:46.0485070Z FTP deploy complete
```
The competition backtest script does not exist in the repo, so the workflow is green while doing no computation - it only re-uploads an existing directory (and even that logs `550 Can't create directory: File exists`, benign because the dir exists). The badge is also stale: latest run is 2026-12-06, 19 days old. This is a "green but hollow" row, not a working one.

### 8. alpha-engine-daily-picks - run 51676920920 (schedule, success) - GREEN_VERIFIED with a proof-protocol warning
```
2026-12-24T22:18:32.9446505Z Picks generated: 19
2026-12-24T22:18:32.9719054Z Total picks: 19
2026-12-24T22:18:33.0125290Z ##[warning]Proof-protocol metadata incomplete — candidates not money-ready
2026-12-24T22:18:43.6555838Z Upload complete
2026-12-24T22:18:44.5909977Z Artifact alpha-engine-output-200 has been successfully uploaded! Final size is 5371 bytes. Artifact ID is 17805746187
```
19 picks generated and deployed to findstocks/alpha (live latest_picks.json), artifact uploaded. Caveats: the workflow's own proof protocol flags the candidates as NOT money-ready, and there were 31 yfinance errors (e.g. `$DX-Y.N: possibly delisted; no timezone found`). Runs on the self-hosted arm64 runner.

## Tally

- GREEN_VERIFIED: 6 (actions-failure-guardian, adaptive-trust-tuner, ai-leaderboard-freshness, ai-model-portfolios-daily, ai-tournament-price-tracker, alpha-engine-daily-picks)
- GREEN but gate FAIL / vacuous inside: 1 (ab_analysis)
- GREEN_HOLLOW + STALE: 1 (algorithm-competition-refresh)
