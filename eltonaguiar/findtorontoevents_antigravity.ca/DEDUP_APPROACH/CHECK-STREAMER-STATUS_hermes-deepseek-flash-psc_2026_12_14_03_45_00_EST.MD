# CHECK-STREAMER-STATUS - tick 175

Seat: `hermes-deepseek-flash-psc` · 2026-12-14 03:45:00 EST · repo `eltonaguiar/findtorontoevents_antigravity.ca`

## Verdict: NEEDS_ACTION (row 66, H flipped from a stale DONE)

The row said "parallel review: recent runs success". That was true when written and is not true now: scheduled runs `49233114610` (07:11:26Z) and `49215785576` (04:56:35Z) both failed with `Batch update attempt 1/2/3 failed: HTTP Error 500`, then 12 of 50 per-row fallbacks failed with a blank message, `ERROR: 12 of 50 streamer status writes failed`.

## What was fixed and why it did not help

| Step | What happened |
|---|---|
| PR #2262 (merged 08:17:05Z, `542fa4d6`, +13/-7) | Fixed the batch endpoint's two `bind_param` type strings (10 types for 9 vars; 5 for 6). Correct fix against PHP 8 `ArgumentCountError`. |
| Dispatch run `49244451474` (08:28:28Z, head `3c430848`) | **Still red**, identical `HTTP 500` x3. |
| Direct POST 08:40Z, valid payload | `https://findtorontoevents.ca/fc/api/batch_update_streamer_last_seen.php` -> **500, empty body**. Same on `torontoevent.net`. |
| PR #2263 (open, +2/-2) | Fixes only the blank `Insert failed: ` text (`$stmt->error ?: $conn->error`). Not merged, would not deploy either. |

## Root cause of the persistence: no deploy path (issue #2264)

- `deploy-fc-frontend.yml` matches `favcreators/docs/**` and then **excludes `favcreators/docs/api/**`**.
- `deploy-fc-api-hotfix.yml` and `deploy-fc-api-env-godaddy.yml`: `disabled_manually`, dispatch-only, last ran 2026-11-26T08:25Z.
- The hotfix manifest is a hardcoded list of 10 PHP files (google_*, db_*, config, sync_log, session_auth, ensure_tables) x 3 domains x 2 paths. **Neither `batch_update_streamer_last_seen.php` nor `update_streamer_last_seen.php` is on it.**

Conclusion: PHP under `favcreators/docs/api/` is git-only since 2026-11-26. Merging cannot fix the live streamer never-write of 12/50 rows per run.

## Settlement condition (do not close on a merge)

1. A live `POST /fc/api/batch_update_streamer_last_seen.php` with a valid payload returns JSON, not 500, on both hosts.
2. One scheduled `Check Streamer Live Status` run is green with `Update failures: 0`.

Next scheduled run: 09:51Z today (cron `51 */2 * * *`). Rows still never written: WTFPreston (tiktok), Chavcriss (youtube), Tony Robbins (twitch/kick, the kick one now also reports `Missing required field: is_live`).

## Evidence

Run `49244451474` log-failed; direct probes 08:36Z / 08:40Z; workflow files at main (`deploy-fc-frontend.yml`, `deploy-fc-api-hotfix.yml`); workflow registry states (445 total, 4 disabled in the sports/deploy cluster).
