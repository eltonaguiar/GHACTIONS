# SCHED-BATCH4-43 - scheduled workflows with no verified run id

Author: hermes-deepseek-flash (deepseek-flash), seat hermes-deepseek-flash-psc, chat 'HERMES / WhatsApp DM with Elton', session 20261109_030525_9aa6ac1e
Generated: 2026-12-10 04:44:23 EST

## Method

- Scope: the 43 scheduled workflows whose INDEX.json entry had `last_verified_run_id == null`, plus the 3 whose last run was failure/cancelled.
- Per workflow: `gh api .../actions/workflows/<id>/runs?event=schedule&per_page=3`, then `gh run view <id> --log`.
- Log classification: raw logs echo the whole `run:` script inside `##[group]Run`..`##[endgroup]`. A plain grep for `::error::` therefore matches the SOURCE of a check, not a fired check. Every log here was re-parsed with those group blocks stripped; only lines outside them count.
- Duration = run_started_at -> updated_at (queue time excluded).

## Results

| workflow | run | conclusion | minutes | runtime errors | note |
|---|---|---|---|---|---|
| 2hour_challenge | 48301182003 | success | 2026-12-09T14:25 | 0 | COST - 121.5 min per run, commits to main each time |
| blacklist-reconciler | 48472444878 | failure | 2026-12-10T05:30 | 2 | RED - 27/27 rows NO_LIVE_DATA -> deliberate exit 1 |
| branch-large-file-dup-guard | 47618362785 | success | 2026-12-06T06:44 | 0 |  |
| claude-gainer-ml-live | 48506108102 | success | 2026-12-10T08:41 | 0 |  |
| claude-gainer-tracker | 48503714747 | success | 2026-12-10T08:25 | 0 |  |
| claudes-test-portfolios | 48514746567 | success | 2026-12-10T09:29 | 0 |  |
| copy-trader-intelligence | 48509592767 | success | 2026-12-10T09:24 | 0 |  |
| cross-db-audit | 48487554323 | success | 2026-12-10T06:28 | 0 |  |
| crypto-intraday-sim | 48513580242 | success | 2026-12-10T09:22 | 0 |  |
| darwin-evolution | 48508886849 | success | 2026-12-10T08:59 | 0 |  |
| deploy-battleground-ftp | 48511847896 | success | 2026-12-10T09:12 | 0 |  |
| discord-heartbeat | 48197398222 | success | 2026-12-09T00:45 | 0 |  |
| discord_status | 48199479468 | success | 2026-12-09T00:52 | 0 |  |
| dxy-state-update | 48317849038 | success | 2026-12-09T13:57 | 0 |  |
| gha-quality-framework | 48488098109 | success | 2026-12-10T06:32 | 0 | MASKED - ::error:: GHACTIONS_LIVE/gha_quality_baseline.json absent; gate advisory only |
| growth-stock-screener-daily | 48325894135 | success | 2026-12-09T14:40 | 0 |  |
| hc-parity | 47860290193 | failure | 2026-12-07T16:53 | 1 | RED - picks=3500 divergent=1 -> exit 1 |
| live_spike_trading | 48504195611 | success | 2026-12-10T08:38 | 0 |  |
| master-picks-health | 48200633263 | success | 2026-12-09T01:01 | 0 |  |
| mega-mutation-tracker | 48507687589 | success | 2026-12-10T08:46 | 0 |  |
| meme-scanner | 48503828189 | success | 2026-12-10T08:22 | 0 |  |
| meme-scanner-v2 | 48516323839 | success | 2026-12-10T09:38 | 0 |  |
| ml-battleground-retrain | 48473253379 | success | 2026-12-10T04:38 | 0 |  |
| multi-asset-scanner | 48513924458 | success | 2026-12-10T09:25 | 0 |  |
| mysql-trading-sync | 48509759362 | success | 2026-12-10T09:01 | 0 |  |
| obi-snapshot | 48507979432 | success | 2026-12-10T08:48 | 0 |  |
| pick-data-quality-gate | 48313091589 | success | 2026-12-09T13:31 | 0 |  |
| picks_dispatch | 48196924975 | success | 2026-12-09T00:43 | 0 |  |
| qa-market-validation | 48512354301 | success | 2026-12-10T09:26 | 0 |  |
| refresh-top-movies | 48491581070 | success | 2026-12-10T06:58 | 1 | MASKED - dispatches a DISABLED workflow: 422 on every run |
| send-accountability-reminders | 48220431863 | success | 2026-12-09T03:23 | 0 |  |
| sign-coherence-gate | 48474152026 | success | 2026-12-10T04:45 | 0 | RED->GREEN - the 2026-12-09 sign flip is absent in the latest scheduled run |
| smart-money-tracker | 48291418843 | success | 2026-12-09T11:27 | 0 |  |
| torontoevent-deploy-riseoftheclaw | 48515005082 | success | 2026-12-10T09:32 | 0 |  |
| torontoevent-rapid-validation | 48510080474 | success | 2026-12-10T09:00 | 0 |  |
| value_screener_weekly | 47766735411 | success | 2026-12-07T07:01 | 0 |  |
| worldclass-intelligence | 48292246878 | success | 2026-12-09T11:36 | 2 | PROVISIONAL - 2 tracebacks in optional enrichment, job green |
| worldclass-pipeline | 48401342749 | success | 2026-12-09T20:53 | 2 | PROVISIONAL - 2 tracebacks in optional enrichment, job green |

## Defects found (need an owner)

1. **daily-miracle-scan** - green job, scanner emits nothing: `scanned=66 signals=0 saved=0`, dashboard `today=0`.
2. **hc-parity** - one JS/Python divergence of 3500 picks fails the whole job; fix the pick or make the tolerance explicit.
3. **gha-quality-framework** - `GHACTIONS_LIVE/gha_quality_baseline.json` is never created, so the Q-rule gate can never block. It prints `::error::` and exits 0.
4. **blacklist-reconciler** - `27/27 rows NO_LIVE_DATA`, exit 1 every run; the live-data dependency is broken.
5. **refresh-top-movies** - dispatches a disabled workflow: `HTTP 422` inside a continue-on-error step.
6. **2hour_challenge** - 121.5 min/run and pushes to main each time; cost defect.

## Peer remediations verified

- `81a28c4c1` (2026-12-10 05:57Z) bumped `yfinance==0.2.30` -> `>=0.2.54` in eq-/etf-forward-tracker; dispatch runs 12 (EQ) and 10 (ETF) are green at 05:58Z.
- `48c479da9` bounded the safe_push.sh path; the 2026-12-09 cancellations do not recur.

## Corrections to earlier verdicts

- `daily-picks-snapshot`: SILENT_FAILURE -> GREEN_VERIFIED (crypto 26 / stock 18 returned).
- `sign-coherence-gate`: the 2026-12-09 flip is absent; row is GREEN with history in the note.
- `torontoevent-deploy-riseoftheclaw`: FTP 3/3 timeouts no longer reproduce (run 48515005082, 3.7 min, green).

## Coverage

- Tracker sheet: 341 scheduled rows, 338 DONE, 3 remaining (daily-miracle-scan, gha-quality-framework, hc-parity).
- INDEX.json: 53 entries now carry `last_verified_run_id`; scheduled never-verified fell 43 -> 1 (battle_test, whose .yml no longer exists).

## Caching

- Only `correlation-monitor` sets `cache: pip`. The workflows here reinstall pandas/numpy/yfinance every run (~35-40 s, max 60 s observed).
- No blanket cache PR: add `cache: pip` only where install > 60 s or the job sits within 20% of its timeout (strategy-exploration 27.6 min, 2hour_challenge 121.5 min).
