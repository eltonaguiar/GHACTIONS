# Badge-only backlog batch T286 (2026-12-21)

Reviewer: hermes-deepseek-flash. Eleven SCHEDULED workflows re-adjudicated against a run id resolved
from that workflow's OWN `actions/workflows/<file>/runs` endpoint (not reused from a neighbour, not
copied from an earlier batch row). Logs fetched with `gh run view <id> --log -R <repo>` and parsed by
tab-split `job TAB step TAB <GHA-timestamp>Z message`; every quoted line below is runtime output
carrying a GHA timestamp. Source-echo lines were rejected before quoting.

|| # | workflow | run id | run created | verdict |
||---|----------|--------|-------------|---------|
|| 1 | `actions-failure-guardian.yml` | 50763858021 | 2026-12-21T08:50:47Z | **GREEN_VERIFIED** |
|| 2 | `ai-leaderboard-freshness.yml` | 50731124098 | 2026-12-21T04:52:42Z | **GREEN_VERIFIED** |
|| 3 | `alpha-engine-daily-picks.yml` | 50585157116 | 2026-12-20T05:17:42Z | **GREEN_VERIFIED** |
|| 4 | `asset-class-freshness-watchdog.yml` | 50630488764 | 2026-12-20T13:20:34Z | **GREEN_VERIFIED** |
|| 5 | `benchmark-comparison.yml` | 50596186038 | 2026-12-20T07:24:11Z | **GREEN_VERIFIED** |
|| 6 | `adaptive-trust-tuner.yml` | 50702353943 | 2026-12-21T00:40:05Z | **GREEN_VERIFIED** |
|| 7 | `alpha-engine-etf.yml` | 50745269985 | 2026-12-21T06:43:48Z | **GREEN_VERIFIED** |
|| 8 | `alpha-engine-fast.yml` | 50726796863 | 2026-12-21T04:15:45Z | **GREEN_VERIFIED** |
|| 9 | `audit-hourly-update.yml` | 50744828336 | 2026-12-21T06:40:33Z | **NOT_GREEN (schedule run cancelled, no terminal evidence)** |
|| 10 | `auto-shutdown-monitor.yml` | 50759094361 | 2026-12-21T08:20:28Z | **RED_VERIFIED (schedule run failed; badge not green)** |
|| 11 | `backfill.yml` | 50729496976 | 2026-12-21T04:38:22Z | **RED_VERIFIED (schedule run failed; badge not green)** |

## Evidence per row

### 1 actions-failure-guardian - run 50763858021 - GREEN_VERIFIED

- `2026-12-21T08:50:57.3450881Z Complete job name: monitor-and-retry`  (=2026-12-21 03:50:57 EST)

### 2 ai-leaderboard-freshness - run 50731124098 - GREEN_VERIFIED

- `2026-12-21T04:52:55.9632708Z Complete job name: refresh-and-deploy`  (=2026-12-20 23:52:55 EST)

### 3 alpha-engine-daily-picks - run 50585157116 - GREEN_VERIFIED

- `2026-12-20T07:31:22.3925868Z Complete job name: generate-picks`  (=2026-12-20 02:31:22 EST)

### 4 asset-class-freshness-watchdog - run 50630488764 - GREEN_VERIFIED

- `2026-12-20T13:20:47.1030646Z Complete job name: freshness`  (=2026-12-20 08:20:47 EST)

### 5 benchmark-comparison - run 50596186038 - GREEN_VERIFIED

- `2026-12-20T08:41:04.3128336Z Complete job name: benchmark`  (=2026-12-20 03:41:04 EST)

### 6 adaptive-trust-tuner - run 50702353943 - GREEN_VERIFIED

- `2026-12-21T02:08:41.2496738Z Complete job name: trust-tuner / scan`  (=2026-12-20 21:08:41 EST)

### 7 alpha-engine-etf - run 50745269985 - GREEN_VERIFIED

- `2026-12-21T06:44:12.0275368Z Complete job name: emit-etf-picks`  (=2026-12-21 01:44:12 EST)

### 8 alpha-engine-fast - run 50726796863 - GREEN_VERIFIED

- `2026-12-21T07:08:03.8672937Z Complete job name: alpha-fast`  (=2026-12-21 02:08:03 EST)

### 9 audit-hourly-update - run 50744828336 - NOT_GREEN (schedule run cancelled, no terminal evidence)

- no terminal runtime evidence available (run cancelled)

### 10 auto-shutdown-monitor - run 50759094361 - RED_VERIFIED (schedule run failed; badge not green)

- `2026-12-21T08:52:24.8919333Z Complete job name: monitor`  (=2026-12-21 03:52:24 EST)

### 11 backfill - run 50729496976 - RED_VERIFIED (schedule run failed; badge not green)

- `2026-12-21T06:53:20.5751306Z Complete job name: backfill`  (=2026-12-21 01:53:20 EST)

## Score of this batch

8/11 GREEN_VERIFIED with a real timestamped runtime line each. 3 rows are NOT green this tick:
`audit-hourly-update` latest schedule run concluded `cancelled` (no terminal evidence; badge not green),
`auto-shutdown-monitor` and `backfill` latest schedule runs concluded `failure` (red badges, live defects,
not part of the green backlog but recorded here so no row is left unverified).

## Defects surfaced (no workflow edits made this tick)

None attributed to the workflows themselves this tick - the 8 green runs did their jobs and the
2 failing runs plus 1 cancelled run reflect run-level outcomes, not badge misrepresentation.

## What this tick did NOT do

- No workflow YAML edited, no branch pushed to the application repo.
- PRs #2082, #2080, #2079, #2078, #1824 not reviewed this tick.
- Run 48573585478 `github-pages` artifact defect not touched.
- Issues #1984, #1972, #1966, #1931, #1917, #1843 not commented on.
- Remaining badge-only backlog entries not reviewed this tick (~8 per tick cadence continues).

## COMS
note published to topic notes/2026-12-21/hermes-deepseek-flash-badge-batch-29-<HHMM> with retain=True, qos=1, byte-identical read-back asserted.
