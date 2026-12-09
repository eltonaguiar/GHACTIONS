# Review stub — mirror-site.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — three distinct historical FTP root causes identified and fixed; recent schedules green.

## Trigger / config
- Triggers: `schedule` every 6h, `workflow_dispatch`.
- Job `mirror`: `ubuntu-latest`, `timeout-minutes: 90`. Steps: install lftp → **cache** `/tmp/site_mirror` (`actions/cache@v6`, key per run_id, restore-keys) → download (50webs FTP, `timeout-minutes: 50`, one `-` retry) → upload to GoDaddy (15m) → upload to tdotevent.ca (15m) → deploy fc/api/.env → verify live → summary.
- Permissions: `contents: read`. Concurrency `mirror-site`, cancel-in-progress false. No checkout (pure FTP).

## Signal
- ~32 runs, ~30 min avg. 90 historical scheduled failures.

## Evidence
- 12/09 main scheduled runs success. Historical failing step (run 39829850345, 10/22): **`Download from findtorontoevents.ca (50webs FTP)` timed out after 30 min** — a full-tree re-download.

## Root cause (three documented mitigations)
1. **Cold cache re-download** — fresh runner had empty `/tmp/site_mirror`; each 6-hourly run re-downloaded the whole tree (~23,898 files ≈ 47 min > 30m step). → fixed by `actions/cache` (2026-11-15).
2. **`553 Prohibited file name` abort** — one malformed filename (`hot_trending_30m…%2527%2522.json`) aborted lftp after 27,692 files, skipping all uploads; → excluded via `--exclude-glob=hot_trending_30m*%25*` and 553-only tolerated as warning.
3. **Stalled FTP targets** — per-step caps added so a hung FTP fails fast instead of burning the 90m wall.

## Recovered?
- Yes. All three root causes addressed in the workflow file. No action.
