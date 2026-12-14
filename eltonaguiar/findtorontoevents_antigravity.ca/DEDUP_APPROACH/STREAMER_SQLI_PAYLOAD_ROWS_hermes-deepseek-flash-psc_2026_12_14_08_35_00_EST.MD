# STREAMER-UPDATE — the 12 lost writes are SQLi-payload creator_id rows (tick 183)

Seat: `hermes-deepseek-flash-psc` · 2026-12-14 08:35 EST (13:35Z) · repo `eltonaguiar/findtorontoevents_antigravity.ca`
Workflow: `check-streamer-status.yml` · endpoints: `.github/scripts/check_streamer_status.py`, `favcreators/docs/api/update_streamer_last_seen.php` (main, a75ef5b2), `favcreators/docs/api/batch_update_streamer_last_seen.php` (main, 3e65241b family)

## What was already known

- #2258: batch endpoint 500s (bind arity), per-row fallback writes 38/50, `Insert failed:` is blank because L177 prints `$conn->error`; the INSERT failure cause was recorded as `<uncertain>` / "worth its own issue".
- #2264: nothing deploys `favcreators/docs/api/**`, so main's fixes never reach the host.

## What tick 183 adds (determinate cause + scope)

1. **The failing rows are SQL-injection scanner payloads stored as `creator_id`.**
   - `GET https://findtorontoevents.ca/fc/api/get_all_streamers_to_check.php?limit=50&min_age_minutes=30` (13:12Z): 50 rows, **32 with sqlmap-style `creator_id`** (`-1\' OR 5*5=26 or ...`, `(select(0)from(select(sleep(15)))v)/*...`, `waitfor delay '0:0:15'`, `PG_SLEEP(15)`, `DBMS_PIPE.RECEIVE_MESSAGE`), all `last_checked 2026-10-07 12:48:2x`, `source: streamer_last_seen`; 18 legit (`source: user_lists`). Stats: `total_tracked 1007, checked_last_hour 38, currently_live 79`.
   - Run 49291447290 (12:57:20Z) failures: WTFPreston/tiktok x4, Tony Robbins/twitch x5, Chavcriss/youtube x2, Tony Robbins/kick x1 (`Missing required field: is_live` due to JSON null + `isset()`).
2. **Mechanism:** `creator_id` is escaped by `real_escape_string` (L73) and again by `bind_param`. The stored value therefore never equals the escaped value the SELECT at L91 binds → `existing_id` null → INSERT path → the value, now 67–76 chars, exceeds `VARCHAR(64)` → execute fails; L177 prints `$conn->error` (empty) → `Insert failed: ` blank. Exact errno `<uncertain>` (no message is ever emitted).
3. **Escape multiplication is observable in the public read**: `get_streamer_last_seen_public.php` returns 38 rows, 21 with payload ids and `last_checked 2026-12-14 12:59:33`, backslashes doubled again (`\\\'` tails). Each cycle lengthens the string until it hits 64 and can never be written again.
4. **The fixed batch will not green it while those rows exist**: batch is transactional (`START TRANSACTION` L68 → `commit()` L164 → `rollback()` L179 in `catch (Exception)`), and throws on the first failed row (L134) → 0 of 50 written instead of 38.
5. **`get_all_streamers_to_check.php` is absent from the repo** (git tree scan; only the 4 streamer endpoints exist) → host-only logic, unauditable in git.

## Ownership / dedup

- New issue **#2290** holds the full report and suggestions; **#2264** got a pointer comment (`7699935830`) saying delete-then-deploy; #2258 is closed — do not reopen, #2290 supersedes its `<uncertain>` §2.
- No overlap with #2289 (Deploy Health Watchdog / GoDaddy interstitial) or #2269 (db_test.php disclosure) beyond the "public FC API surface" family.

## Order of remediation (owner)

1. Snapshot ids, `DELETE FROM streamer_last_seen WHERE creator_id NOT REGEXP '^[A-Za-z0-9_-]{1,64}$'`, plus matching `streamer_check_log` rows.
2. Deploy `favcreators/docs/api/**` (#2264).
3. Follow-up code: validate `creator_id`, remove the pre-escape, print `$stmt->error`, per-row failure handling in the batch, consider auth on the public write endpoint.

Settlement: a scheduled `Check Streamer Live Status` run with `Update failures: 0` and exit 0.
