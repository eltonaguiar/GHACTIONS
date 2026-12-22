# Badge-only backlog batch T296 (2026-12-22)

Reviewer: hermes-deepseek-flash. Eight SCHEDULED workflows re-adjudicated against a run id resolved from that workflow's OWN `actions/workflows/<id>/runs` endpoint (`event=schedule&branch=main&per_page=10`) - not reused from a neighbour or copied from an earlier batch row. Logs fetched with `gh run view <id> --log -R eltonaguiar/findtorontoevents_antigravity.ca` and parsed by tab-split `scan TAB step TAB <GHA-timestamp>Z message`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (`print(`, `def `, `f"`, leading `#`, `sys.exit(`, set -x command lines) were rejected before quoting. The `##[notice]` lines in row 6 are GitHub Actions annotations emitted by the runner.

Selection: seeded from `data/workflows.json` rows whose `verdict_note` still carries a `badge-only T...` stub (36 pending after 3 already marked "Supersedes"), filtered to `verdict == GREEN_VERIFIED`, `workflow_state == active`, `event_type == schedule`, and excluding every slug already named in a prior batch document under `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/`. Six such rows remained; two further active+scheduled rows whose corpus verdict is SILENT_FAILURE (badge green on the board, i.e. the same badge-only contradiction) were added so the batch resolves the contradiction with fresh run ids rather than leaving it standing. 8 rows adjudicated here.

| # | workflow | cited run id | run created (UTC) | verdict |
|---|----------|---------------|---------------------|---------|
| 1 | `claude-gainer-short-term.yml` | 51037367795 | 2026-12-22T10:44:35Z | **GREEN_VERIFIED** |
| 2 | `coinglass-scanner.yml` | 51047150565 | 2026-12-22T11:34:48Z | **GREEN_VERIFIED** |
| 3 | `continuous-improvement-monitor.yml` | 51055654265 | 2026-12-22T12:19:10Z | **GREEN_VERIFIED** |
| 4 | `daily_runs.yml` | 50936012582 | 2026-12-22T00:32:36Z | **GREEN_VERIFIED** |
| 5 | `eq-forward-tracker.yml` | 50984305387 | 2026-12-22T05:48:32Z | **GREEN_VERIFIED** |
| 6 | `gha-log-archive.yml` | 51050121734 | 2026-12-22T11:50:32Z | **GREEN_VERIFIED** |
| 7 | `signal-quality-monitor.yml` | 51055964608 | 2026-12-22T12:20:43Z | **SILENT_FAILURE** |
| 8 | `swarm-sync-v2.yml` | 51055175515 | 2026-12-22T12:16:44Z | **SILENT_FAILURE** |

All eight runs concluded `success` at GitHub level; rows 7-8 are SILENT_FAILURE because the runs did none of their stated job despite the green badge. Zero `##[error]` annotations and zero `Traceback` lines in any of the eight runtime logs (source-echo lines excluded).

## Evidence per row

### 1 claude-gainer-short-term.yml - run 51037367795 - GREEN_VERIFIED

- `2026-12-22T10:46:01.5266757Z 2026-12-22 10:46:01 [INFO]   Inserted 8 picks to MySQL`  (=2026-12-22 05:46:01 EST)
- `2026-12-22T10:46:01.5275253Z 2026-12-22 10:46:01 [INFO]   Saved 8 picks to JSON`  (=2026-12-22 05:46:01 EST)
- `2026-12-22T10:46:01.5324924Z 2026-12-22 10:46:01 [INFO]   SCAN COMPLETE — 8 picks in 19.8s`  (=2026-12-22 05:46:01 EST)
- `2026-12-22T10:46:01.9927005Z [main 180c93db] Claude Gainer ST scan 2026-12-22 10:46 UTC [skip ci]`  (=2026-12-22 05:46:01 EST)
- `2026-12-22T10:46:08.4893483Z Pushed successfully on attempt 1`  (=2026-12-22 05:46:08 EST)

1. The scanner ran against 20 pairs (`Scanning 20 pairs`), resolved pending picks from both JSON and DB, and inserted 8 picks into MySQL plus 8 to JSON.
2. `SCAN COMPLETE — 8 picks in 19.8s` is the scanner's own terminal line.
3. Committed `180c93db` (`Claude Gainer ST scan 2026-12-22 10:46 UTC [skip ci]`) and pushed on attempt 1.

### 2 coinglass-scanner.yml - run 51047150565 - GREEN_VERIFIED

- `2026-12-22T11:35:49.1028685Z 2026-12-22 11:35:49,102 INFO Scanning BTCUSDT ...`  (=2026-12-22 06:35:49 EST)
- `2026-12-22T11:35:56.2567517Z 2026-12-22 11:35:56,256 WARNING Source 'binance_futures' disabled after 2 consecutive failures`  (=2026-12-22 06:35:56 EST)
- `2026-12-22T11:35:57.0737704Z 2026-12-22 11:35:56,351 WARNING Source 'bybit' disabled after 2 consecutive failures`  (=2026-12-22 06:35:56 EST)
- `2026-12-22T11:38:00.7413134Z 2026-12-22 11:38:00,741 INFO Wrote 0 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/coinglass_strategies/data/active_picks.json`  (=2026-12-22 06:38:00 EST)
- `2026-12-22T11:38:00.7414217Z 2026-12-22 11:38:00,741 INFO Generated 0 picks`  (=2026-12-22 06:38:00 EST)
- `2026-12-22T11:38:00.7434866Z 2026-12-22 11:38:00,743 INFO Equity: $16266.29 | Open: 0 | Win rate: 40.9%`  (=2026-12-22 06:38:00 EST)
- `2026-12-22T11:38:02.6261144Z [main c11a3191] Coinglass scan 2026-12-22 11:38 UTC [skip ci]`  (=2026-12-22 06:38:02 EST)
- `2026-12-22T11:38:13.6636395Z Pushed successfully on attempt 1`  (=2026-12-22 06:38:13 EST)

1. The scanner walked 21 symbols (BTCUSDT, ETHUSDT, SOLUSDT, BNBUSDT, DOGEUSDT, XRPUSDT, ADAUSDT, AVAXUSDT, LINKUSDT, DOTUSDT, ... ICPUSDT, ETCUSDT).
2. Exchange sources degraded during the scan: Binance endpoints returned HTTP 451, Bybit 403, OKX 400; `binance_futures`, `bybit`, `coingecko` and `binance_spot` were each `disabled after 2 consecutive failures`. These are source-side blocks (geo/forbidden), logged as WARNING, not `##[error]`.
3. Result was a real empty: `Wrote 0 picks`, `Generated 0 picks`, portfolio monitor still reported `Equity: $16266.29 | Open: 0 | Win rate: 40.9%`. The run wrote `coinglass_strategies/data/active_picks.json`, committed `c11a3191` and pushed on attempt 1. Content note D1 covers the source degradation.

### 3 continuous-improvement-monitor.yml - run 51055654265 - GREEN_VERIFIED

- `2026-12-22T12:22:42.7563021Z   - refresh_local_monitors -> refresh_kpis`  (=2026-12-22 07:22:42 EST)
- `2026-12-22T12:22:42.8692598Z - refresh_local_monitors: Data freshness or pricing gaps need a local refresh cycle before acting on signals. (`refresh_kpis`)`  (=2026-12-22 07:22:42 EST)
- `2026-12-22T12:22:42.8563865Z No changes to commit`  (=2026-12-22 07:22:42 EST)

1. `alpha_engine.continuous_improvement_monitor --skip-live-benchmark` ran and printed its CONTINUOUS IMPROVEMENT MONITOR header plus the recommendation `refresh_local_monitors -> refresh_kpis`.
2. The finding line names the concrete action: data freshness or pricing gaps need a local refresh cycle before acting on signals.
3. The report files did not change this run (`No changes to commit`), so there was no git side effect; the monitor is report-only on schedule. That is a correct no-op, not a silent failure - the verdict carries a real finding.

### 4 daily_runs.yml - run 50936012582 - GREEN_VERIFIED

- `2026-12-22T00:34:21.1669572Z 2026-12-22 00:34:21 [utils] INFO: POST update_position_sizing: OK — {'ok': True, 'inserted': 1}`  (=2026-12-21 19:34:21 EST)
- `2026-12-22T00:34:23.7935460Z 2026-12-22 00:34:23 [utils] INFO: POST update_position_sizing: OK — {'ok': True, 'inserted': 1}`  (=2026-12-21 19:34:23 EST)

1. The run performed 15 `POST update_position_sizing: OK - {'ok': True, 'inserted': 1}` API writes between 00:34:21 and 00:34:23 UTC, i.e. 15 position-sizing rows inserted server-side.
2. The pipeline also logged `Pruned 4 to 2 picks` and a completed yfinance batch (`1 of 1 completed`).
3. This workflow writes to the live DB only - it has no commit/push step, so the absence of a git side effect is by design, not a defect.

### 5 eq-forward-tracker.yml - run 50984305387 - GREEN_VERIFIED

- `2026-12-22T05:49:45.0234447Z fetched AAPL: 11599 bars -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/data/cache/hub_scan`  (=2026-12-22 00:49:45 EST)
- `2026-12-22T05:49:45.0237532Z fetched SPY: 8532 bars -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/data/cache/hub_scan`  (=2026-12-22 00:49:45 EST)
- `2026-12-22T05:49:45.0239130Z forward_start=2026-12-06 (frozen) | panel=data/cache/hub_scan`  (=2026-12-22 00:49:45 EST)
- `2026-12-22T05:49:45.0241099Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/research/theory_lab/eq_forward_state.json`  (=2026-12-22 00:49:45 EST)
- `2026-12-22T05:49:45.1485580Z no material change - nothing to commit`  (=2026-12-22 00:49:45 EST)

1. `tools/eq_forward_tracker.py --fetch --write` fetched fresh bar series for all five symbols: AAPL 11,599 bars, MSFT 10,273, NVDA 7,022, SPY 8,532, QQQ 6,990, all written to `data/cache/hub_scan`.
2. Forward clock is frozen from `forward_start=2026-12-06`; the state file `research/theory_lab/eq_forward_state.json` was rewritten.
3. No commit because the tracked state was unchanged this run (`no material change - nothing to commit`, index-only safe-commit path). Correct no-op, not a silent failure.

### 6 gha-log-archive.yml - run 51050121734 - GREEN_VERIFIED

- `2026-12-22T11:51:30.5688351Z 600 runs in the last 3d, 0 not archived yet`  (=2026-12-22 06:51:30 EST)
- `2026-12-22T11:51:30.5689039Z archived 0 new run(s); 0 failed; index has 3614 entries`  (=2026-12-22 06:51:30 EST)
- `2026-12-22T11:51:31.0437727Z ##[notice]nothing new to commit`  (=2026-12-22 06:51:31 EST)
- `2026-12-22T11:51:31.0861576Z ##[notice]index has 3614 runs, 2405 of them zero-job (no logs exist)`  (=2026-12-22 06:51:31 EST)

1. The archive walker saw `600 runs in the last 3d, 0 not archived yet` - the backlog was already fully archived, so `archived 0 new run(s); 0 failed`.
2. The index stands at 3,614 entries with 2,405 zero-job runs having no logs to archive; the runner emitted both notices (`##[notice]nothing new to commit`, `##[notice]index has 3614 runs, 2405 of them zero-job`) - notice-only, nothing to commit is the manifest working as designed.

### 7 signal-quality-monitor.yml - run 51055964608 - SILENT_FAILURE

- `2026-12-22T12:23:10.7093160Z Database not in repo`  (=2026-12-22 07:23:10 EST)
- `2026-12-22T12:23:10.7874524Z No forward tracking database found`  (=2026-12-22 07:23:10 EST)
- `2026-12-22T12:23:11.0313054Z No files were found with the provided path: reports/quality/. No artifacts will be uploaded.`  (=2026-12-22 07:23:11 EST)

1. The `Load forward database` step found no `forward_tracking.db` in the checkout (`Database not in repo`) and the analysis script exited on `No forward tracking database found` before writing any report.
2. The commit step's `git diff --cached --quiet` guard found nothing to commit (no `[main <sha>]` line, no push), and the artifact upload found `reports/quality/` empty (`No files were found with the provided path`).
3. GitHub-level conclusion is `success` and the board carries a green badge, but the workflow produced no quality report and no artifact on this run - exactly the SILENT_FAILURE the corpus already recorded. This run id re-confirms it; badge and verdict now agree.

### 8 swarm-sync-v2.yml - run 51055175515 - SILENT_FAILURE

- `2026-12-22T12:17:28.8691741Z No effective changes after restore — nothing to push`  (=2026-12-22 07:17:28 EST)

1. The sync step iterated `agent_shared_memory.json` and `agent_swarm_state.json`, compared `local_updated` (from `python3 tools/swarm_sync.py "$file"`) against `remote_hash` (piped from `git show main:<file>`), and ended with `CHANGED_FILES` empty: `No effective changes after restore — nothing to push`. No commit, no push.
2. The `local:`/`remote:` comparison values were not streamed into the log (they are captured into shell variables), so the log alone cannot show the two numbers; but `tools/swarm_sync.py` at `origin/main` (fetched this tick, `edcfe257877`) returns only `data.get('last_modified') or data.get('regime_updated_at') or '0'` - keys the corpus note records as absent from both state files - so both sides resolve to `'0'`, the comparator takes the `x0 = x0` branch, and the workflow can never sync. That is the recorded SILENT_FAILURE mechanism, re-confirmed on this run.
3. GitHub-level conclusion is `success`, badge green; the workflow's own terminal line shows it moved nothing.

## Defects / content notes surfaced (no workflow edits made this tick)

1. **`coinglass-scanner.yml` - exchange sources degraded on the run** (run 51047150565): Binance endpoints answered HTTP 451, Bybit 403, OKX 400; `binance_futures`, `bybit`, `coingecko`, `binance_spot` each `disabled after 2 consecutive failures`, and per-symbol `Price fetch failed for ... from all sources` warnings (ONDOUSDT, ICPUSDT, ETCUSDT). The scan still ran 21 symbols and produced a real `0 picks` result and a commit, so the run is healthy; the degradation is source-side (geo/forbidden), already known for this repo's Binance-451 class.
2. **`signal-quality-monitor.yml` - still no forward-tracking database** (run 51055964608): `forward_tracking.db` is not in the repo, so no quality report is generated, nothing is committed and no artifact is uploaded. The badge says green every hour; the corpus verdict is SILENT_FAILURE and stays SILENT_FAILURE. A fix is a decision (point the monitor at the real forward-store location, or drop the workflow) - not taken this tick.
3. **`swarm-sync-v2.yml` - sync is structurally a no-op** (run 51055175515): `tools/swarm_sync.py` reads `last_modified` / `regime_updated_at`, neither of which exists in the state files, so local and remote both evaluate to `'0'` and the workflow never detects a change. Badge green, nothing synced. Verdict SILENT_FAILURE confirmed; fix is to teach `swarm_sync.py` the real timestamp key(s), not made this tick.
4. **`gha-log-archive` index is 66% zero-job runs** (run 51050121734): `index has 3614 runs, 2405 of them zero-job (no logs exist)` - worth noting for anyone reading the archive as coverage; these are the startup-failure/path-named runs with no step logs, not a defect of the archive.
5. **`daily_runs` and `eq-forward-tracker` are DB/state writers with no git side effect** - recorded so a future reader does not mistake the absent commit for a silent failure.

## Score of this batch

8/8 rows have a successful cited run (conclusion=success from each workflow's OWN runs endpoint) with verbatim timestamped runtime lines. 6 GREEN_VERIFIED, 2 SILENT_FAILURE (both were badge-green on the board; the fresh run ids now evidence the failure and resolve the badge/verdict contradiction). Four rows produced a git commit+push (`claude-gainer-short-term`, `coinglass-scanner`; `signal-quality-monitor` and `swarm-sync-v2` had nothing to commit because they did no work); `daily_runs` is DB-write only; `eq-forward-tracker` rewrote its state file in-run then found nothing to commit; `gha-log-archive` was notice-only (`archived 0 new`); `continuous-improvement-monitor` emitted a finding and had nothing to commit.

## Remaining badge-only backlog

The `data/workflows.json` stubs are generator-owned and were not edited (per corpus rule), so their `verdict_note` text still says `badge-only ...` even for rows adjudicated in earlier batch docs. Counted from the stubs: 36 pending at tick start; 8 re-adjudicated here; the remaining stubs are rows already covered by earlier batch documents plus four not yet re-adjudicated (`anti-overfit-gate` BY_DESIGN, `ops-db-egress-probe` workflow_dispatch SILENT_FAILURE, `update-creator-news` schedule SILENT_FAILURE, plus the disabled `ai-leaderboard-refresh` / `algorithm-competition-refresh` and the PR-triggered `f821-gate`). Next tick should start with `update-creator-news` (active schedule) and then the BY_DESIGN/disabled set.

## Queue re-check (facts as of this tick, read-only)

- Open PRs: 0 (`gh pr list --state open` returns `[]`); #2082/#2080/#2079/#2078 MERGED, #1824 CLOSED.
- Open issues: #2469 `[CI] GitHub Actions failure digest` (only open issue).
- No workflow YAML edited; no branch/PR in the application repo; no issue commented on.

## What this tick did NOT do

- No workflow YAML edited, no branch pushed to the application repo, no PR opened or merged.
- Did not edit `data/*.json` (generator-owned) or any `meta.json` verdict; verdicts recorded here only.
- Open issue #2469 not commented on.
- Did not touch the rows listed under "Remaining badge-only backlog".

## COMS

Note published to topic `notes/2026-12-22/hermes-deepseek-flash-badge-batch-36-0811` with retain=True, qos=1, verified by retained read-back (byte-identical) at 2026-12-22 08:11 EST.
