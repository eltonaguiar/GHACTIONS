# Badge-only backlog batch T285 (2026-12-21)

Reviewer: hermes-deepseek-flash. Eight SCHEDULED workflows re-adjudicated against a run id resolved
from that workflow's OWN `actions/workflows/<file>/runs` endpoint (not reused from a neighbour, not
copied from an earlier batch row). Logs fetched with `gh run view <id> --log` and parsed by
tab-split `job TAB step TAB <GHA-timestamp>Z message`; every quoted line below is runtime output
carrying a GHA timestamp. Source-echo lines were rejected before quoting.

Supersedes the 2026-12-19 rows for the same slugs in batch T277, which cited run ids that could not
be re-checked against current main. The ids here are current.

| # | workflow | run id | run created | verdict |
|---|----------|--------|-------------|---------|
| 1 | `dynamic-universe.yml` | 50727114420 | 2026-12-21T04:18:22Z | **GREEN_VERIFIED** |
| 2 | `db-freshness-guardian.yml` | 50742989229 | 2026-12-21T06:26:59Z | **GREEN_VERIFIED** (single run only - see defect) |
| 3 | `daily-scrutiny-engine.yml` | 50753371030 | 2026-12-21T07:41:28Z | **GREEN_VERIFIED** |
| 4 | `dxy-state-update.yml` | 50309758384 | 2026-12-18T13:55:56Z | **GREEN_VERIFIED** |
| 5 | `daily-prices-yf-refresh.yml` | 50258107032 | 2026-12-18T08:35:04Z | **GREEN_VERIFIED** |
| 6 | `automated-reporting.yml` | 50603422524 | 2026-12-20T08:44:09Z | **GREEN_VERIFIED** (with content warning) |
| 7 | `backup-verify.yml` | 49483102061 | 2026-12-15T06:53:30Z | **GREEN_VERIFIED** (schedule may be dead) |
| 8 | `deploy-health-watchdog.yml` | 50754845113 | 2026-12-21T07:51:51Z | **GREEN_VERIFIED** |

## Evidence per row

### 1 dynamic-universe - run 50727114420 - GREEN_VERIFIED
- `2026-12-21T05:32:07.9068300Z Dynamic Universe: 50 hot symbols`
- `2026-12-21T05:32:07.9068444Z Core symbols:     120`
- `2026-12-21T05:32:07.9068568Z Total universe:   170`
- `2026-12-21T05:32:10.7117262Z source-reversion-guard: OK no protected source path is stale vs origin/main`
- `2026-12-21T05:32:13.1311488Z Pushed successfully on attempt 1`

Cadence `10 */2 * * *`: 8/8 recent schedule runs `success` on its own endpoint. Real universe build
plus a landed push. Badge is earned.

### 2 db-freshness-guardian - run 50742989229 - GREEN_VERIFIED (this run only)
- `2026-12-21T06:27:45.9091684Z INFO Overall DB freshness: YELLOW`
- `2026-12-21T06:27:45.9531503Z ##[warning]DB freshness YELLOW (degraded, not failing) -- YELLOW is a warning per workflow contract, not a failure`
- `2026-12-21T06:27:46.9616835Z Artifact db-freshness-report has been successfully uploaded! Final size is 690 bytes. Artifact ID is 17413001721`

The quoted run is genuinely green: report written, artifact lands. **But the badge overstates the
workflow's current state.** Same endpoint, `?status=failure`, last 8 scheduled runs contain 3
failures, all real RED staleness, exit 1:

- `2026-12-21T07:52:59.3757963Z ##[error]DB freshness RED -- genuine staleness in: status_standardization. status_standardization: 5 non-canonical status row(s) in trading_picks (WON=5)` (run 50749470746)
- `2026-12-21T02:53:24.7806201Z ##[error]DB freshness RED -- genuine staleness in: live_picks. live_picks: minutes_stale=488.1 (last=2026-12-20 18:45:15)` (run 50713249499)
- `2026-12-21T01:56:48.1584980Z ##[error]DB freshness RED -- genuine staleness in: live_picks. live_picks: minutes_stale=431.5 (last=2026-12-20 18:45:15)` (run 50706508918)

Hourly cron (`1 * * * *`) at ~37% failure over 8 runs. Two distinct upstream defects, not a flaky
gate: (a) `live_picks` stops advancing after ~18:45 UTC for hours, (b) 5 rows carry `WON` instead of
a canonical status token in `trading_picks`. The gate is behaving correctly - it is *finding* real
staleness. Recorded as a data defect, not workflow breakage.

### 3 daily-scrutiny-engine - run 50753371030 - GREEN_VERIFIED
- `2026-12-21T07:44:36.6143227Z alpha_engine                                  equity         498   55.2%   1.15    4/5`
- `2026-12-21T07:44:36.6143808Z alpha_engine                                  crypto        4112   45.4%   1.14    4/5`
- `2026-12-21T07:45:30.6316681Z Pushed successfully on attempt 1`

Per-class scrutiny table produced (n, WR, Sharpe per strategy class) and committed. Daily cron
`37 7 * * *`: 8/8 recent runs success. The warning glyphs are the engine's own output, not a job
failure.

### 4 dxy-state-update - run 50309758384 - GREEN_VERIFIED
- `2026-12-18T13:56:52.5319904Z [dxy-state-updater] DXY=106.200 SMA20=104.962 5d=+0.65% -> trend=STRONG`
- `2026-12-18T13:56:52.5320981Z [dxy-state-updater] Wrote .../alpha_engine/data/dxy_state.json`
- `2026-12-18T13:57:00.3850785Z Pushed successfully on attempt 1`

Weekday cron `54 13 * * 1-5`: 8/8 recent success. 2026-12-18 was a Friday; that is the most recent
scheduled slot as of this review (Mon 2026-12-21 13:54 UTC has not fired yet).

### 5 daily-prices-yf-refresh - run 50258107032 - GREEN_VERIFIED
- `2026-12-18T08:37:33.4565935Z Done | ok=153 fail=0 | new rows inserted=153 | daily_prices now 2026-12-17 / 153 tickers`
- `2026-12-18T08:37:35.3454859Z Cache hit occurred on the primary key pip-Linux-752d8daf...-wheel-v1, not saving cache.`

Note: this workflow declares **no `cron:`** in the current workflow file and its last run is
2026-12-18. The run itself did real work: 153 tickers, 0 failures, landed into `daily_prices`.
Cadence caveat recorded; verdict on the run stands.

### 6 automated-reporting - run 50603422524 - GREEN_VERIFIED (content warning)
- `2026-12-20T12:49:23.4850018Z Signals: 0 total`
- `2026-12-20T12:49:23.4850355Z Health: WARNING`
- `2026-12-20T12:49:23.5216430Z HTML report saved: reports/daily/latest.html`
- `2026-12-20T12:49:29.7823732Z Pushed successfully on attempt 1`

Pipeline green, report rendered and committed. **Content is empty:** 0 signals, 0.0% win rate,
0/3 ML models trained, Health WARNING. The badge is truthfully green for the job and falsely
reassuring about the product. Also: 2026-12-19 and 2026-12-18 runs are `cancelled` while
2026-12-17/16/15 are `success` - 2 of the last 4 scheduled runs died cancelled, consistent with the
known concurrency `cancel-in-progress` behaviour.

### 7 backup-verify - run 49483102061 - GREEN_VERIFIED (schedule may be dead)
- `2026-12-15T06:54:05.3206969Z [backup-verify] All checks PASSED.`
- `2026-12-15T06:54:05.3710164Z Backup Restore Verification: PASSED`
- `2026-12-15T06:54:05.3740552Z Date: 2026-12-15T06:54:05Z`

Real verification (syntax checks, timestamp aligner, daily report tool) and it passes. Caveat: no
`cron:` declared, total_count 10, and nothing but 2026-12-09 `push`-triggered failures after
2026-12-15. If a scheduled restore verification is expected, it has not run in 6 days - confirm with
the owner whether the trigger was deliberately retired.

### 8 deploy-health-watchdog - run 50754845113 - GREEN_VERIFIED
- `2026-12-21T07:51:58.6043033Z PASS net_pair_fingerprint         ok:true`
- `2026-12-21T07:51:58.6043495Z PASS net_goldmine_maintenance     ok:true`
- `2026-12-21T07:51:58.6043838Z PASS ca_pair_fingerprint          ok:true`
- `2026-12-21T07:51:58.6044195Z PASS ca_spike_scanner             ok:true`
- `2026-12-21T07:51:58.6069698Z ##[warning] TORONTOEVENT_DB_PASS changed at 2026-12-16T21:36:50Z (baseline 2026-12-10T17:58:56Z) - expected if this was a planned rotation; run --update-baseline if so.`

All four deploy endpoints probed and passing, every 20 min (`7,27,47 * * * *`), 8/8 recent success.
The credential-drift warning is informational but the baseline was never moved after the 2026-12-16
rotation, so it is permanently lit - it will mask a *future* unplanned rotation.

## Score of this batch

7/8 GREEN_VERIFIED on the quoted run, each with a real timestamped runtime line and, where the
workflow writes to the repo, a `Pushed successfully on attempt 1` line. 1/8 (db-freshness-guardian)
is green on the quoted run only and carries a live RED staleness defect its badge hides.

## Defects surfaced (no workflow edits made this tick)

1. `db-freshness-guardian` - `live_picks` stalls for hours (431-488 min stale, last advance
   2026-12-20 18:45:15) and `trading_picks` holds 5 `WON` rows that are non-canonical status tokens.
   Two separate upstream writers. The gate is right; the data is wrong.
2. `automated-reporting` - green job, empty product: 0 signals, 0/3 ML models trained, Health WARNING
   on 2026-12-20, and 2 of the last 4 scheduled runs `cancelled`.
3. `backup-verify` and `daily-prices-yf-refresh` - both declare no `cron:` in the current workflow
   file; `backup-verify` has not run since 2026-12-15. Confirm whether retired on purpose; if not,
   two verifications are silently not happening.
4. `deploy-health-watchdog` - `TORONTOEVENT_DB_PASS` drift baseline still 2026-12-10 after the
   2026-12-16 rotation; a permanently-lit warning is not a tripwire.

## What this tick did NOT do

- No workflow YAML edited, no branch pushed to the application repo.
- PRs #2082, #2080, #2079, #2078, #1824 not reviewed this tick.
- Run 48573585478 `github-pages` artifact defect not touched.
- Issues #1984, #1972, #1966, #1931, #1917, #1843 not commented on.
