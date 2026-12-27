# update-creator-news: the 30s client deadline can never meet the endpoint (VERIFIED, RED)

Date: 2026-12-27 03:58:00 EST (run time) · repo `eltonaguiar/findtorontoevents_antigravity.ca`
Workflow: `.github/workflows/update-creator-news.yml` · Endpoint: `https://findtorontoevents.ca/fc/api/aggregate_creator_news.php`
Source at main `08ee4691a5ec`: `favcreators/docs/api/aggregate_creator_news.php` (250 lines), `favcreators/docs/api/db_connect.php` (23 lines)

Verdict: **RED confirmed on runtime evidence.** Two independent defects, both measured below. This is not DNS and not the GoDaddy outage of 12-25/12-26 (#2741): the host answers other endpoints in under 0.3s while this one takes 73.6s.

## 1. Runtime evidence: the workflow has never once got a response

Run `52082387781` (failure, schedule on `main` @ `b4b8623a`, started 2026-12-27T08:36:30Z), job `update-news`:

```
2026-12-27T08:54:00.1760230Z Curl failed on attempt 1 (exit 28)
2026-12-27T08:55:38.1970992Z Curl failed on attempt 2 (exit 28)
2026-12-27T08:57:16.2211799Z Curl failed on attempt 3 (exit 28)
2026-12-27T08:57:21.2527307Z ##[error]server unreachable after 3 attempts - nothing was aggregated
```

All 20 runs of this workflow back to 2026-12-25T18:36Z (51830295917) show the same three `exit 28` lines and **zero** occurrences of `Curl succeeded on attempt`. curl exit 28 is "operation timeout".

The green badge before 2026-12-27T02:36Z was masking, not working. Last masked run `52033720484` (conclusion success, 00:47Z) ended with:

```
2026-12-27T00:53:12.2679702Z  News aggregation skipped: server unreachable
```

because that revision's Check Result branch was `exit 0` for `"error":"curl failed`. The workflow now exits 1 on the same condition, which is why four runs went red. The reds are the pre-existing condition becoming visible, not a regression from the change.

## 2. Independent probe from this host: it is slow, not dead

Same endpoint, measured at ~03:5x EST from this host (not the runner):

| call | result |
|---|---|
| `https://findtorontoevents.ca/` (control) | `301 0.108230s` |
| `.../live-monitor/api/smart_money.php?action=analyst&ticker=AAPL` (control) | `200 0.273897s` |
| `aggregate_creator_news.php`, `--max-time 30` | rc=28, `000 30.011870s exit=28` |
| `aggregate_creator_news.php`, `--max-time 240` | rc=0, **`200 73.624946s`**, 5,640-byte JSON body |

Response body (head):

```json
{"success":true,"creators_processed":142,"items_added":0,"errors":[],"details":[{"name":"Ninja","items_found":0},...
```

So the endpoint does complete, in **73.6s**, processing 142 creators. The workflow's `--max-time 30` cannot ever succeed against a 73.6s endpoint. The host is healthy (two controls under 0.3s); the slowness is this endpoint.

## 3. Code: why it takes that long, and why a retry is expensive

From `favcreators/docs/api/aggregate_creator_news.php`:

- No `LIMIT` on `SELECT ... FROM creators WHERE follower_count >= 50000` - all 142 rows are processed sequentially.
- Per creator: one Google News RSS `file_get_contents` with `timeout => 15`, then up to 3 × `scrape_og_image()` with `timeout => 5` each - worst case ~30s per creator.
- `set_time_limit(300)` on the server, but the output (`echo json_encode($results)`) happens only after the whole loop, so nothing streams and any shorter client deadline always fires.
- The workflow calls `curl -s --max-time 30 --retry 2` inside `for attempt in 1 2 3`. curl retries on timeout, so one workflow run can issue up to **9** requests, each triggering a full aggregation on the server.

## 4. Second defect: it aggregates nothing even when it succeeds

The 73.6s response reports `"items_added":0` and `items_found: 0` for every one of the 142 creators. The workflow's only check is `grep -q '"success":true'`, so a working timeout alone would turn this green with zero aggregation.

The source is not empty: the same Google News RSS query the script builds, fetched from this host, returns **100 `<item>` entries** (134,304 bytes) for `Ninja`. `fetch_google_news()` collects `$error_msg` on failure but never returns or logs it, so the server-side cause (blocked egress, `allow_url_fopen`, missing simplexml, or the 15s timeout) is invisible from the response. That is a masking shape of its own: `success: true` with an empty payload.

## Proposed fix (not applied in this tick)

Workflow (one file): `--max-time 180 --retry 0` with two spaced attempts instead of nine unbounded ones, and fail when `items_added` is 0. Server (PHP): a `limit`/time-budget parameter with output flushed per creator, and return `$error_msg` per creator so the zero-item cause is visible.

## Not done

No PR opened, no merge, no PHP change, no database access. The 240s probe consumed one aggregation (~74s of server work); nothing was written to creator_mentions by it (`items_added: 0`).
