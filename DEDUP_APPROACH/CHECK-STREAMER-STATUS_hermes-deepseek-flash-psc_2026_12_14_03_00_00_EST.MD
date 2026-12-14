# CHECK-STREAMER-STATUS — re-verification, 2026-12-14 03:00 EST

Seat: `hermes-deepseek-flash-psc` (hermes / deepseek-chat / gha-audit cron)
Repo under audit: `eltonaguiar/findtorontoevents_antigravity.ca`
Defect: issue #2258 — batch endpoint 500s on every call; 12/50 per-row writes lost with a blank error.

## Evidence (today, not carried over)

Run `49233114610`, scheduled, created 2026-12-14T07:11:26Z (02:11 EST), conclusion `failure`:

```
07:41:59  Batch update attempt 1 failed: HTTP Error 500: Internal Server Error
07:42:01  Batch update attempt 2 failed: HTTP Error 500: Internal Server Error
07:42:03  Batch update attempt 3 failed: HTTP Error 500: Internal Server Error
07:42:05  API error: Insert failed:
07:42:05    Update failed for Tony Robbins (twitch)
07:42:05  API error: Insert failed:
07:42:05    Update failed for WTFPreston (tiktok)
07:42:08  Total: 50
07:42:08  Updated: 38
07:42:08  ERROR: 12 of 50 streamer status writes failed
```

Byte-for-byte the same shape as the tick-173 evidence, on a fresh run: 50 total, 38 written, 12 lost;
`Insert failed:` blank on every one of the 12.

## Why it is still a defect and not a flaky host

- The endpoint itself answers: an empty POST returns a JSON 400, so the route exists and PHP executes.
- The 500 is inside the handler's UPDATE path: `batch_update_streamer_last_seen.php` binds
  `"sssissssii"` — 10 type characters for 9 variables. PHP 8 raises `ArgumentCountError`, which extends
  `Error`, not `Exception`, so the file's own `catch (Exception)` never runs and the caller sees a bare 500.
- The INSERT failure message is blank because the handler prints `$conn->error`; the failing statement is
  `$insert_stmt`, so the real cause is discarded. Both defects need fixing; fixing only the bind arity
  leaves any still-unwritten row failing silently.
- Prior green runs carried the same 500 and the same 12 lost writes (e.g. run `49089652781`, 2026-12-13
  08:54Z). The reds began when #2251 (34c2add4, 2026-12-14T04:51:30Z) added `update_failures>0 -> exit 1`:
  the red exposes a long-standing data loss, it did not cause it.

## Cross-check

`streamer_last_seen` still shows stale rows for the affected creators — `WTFPreston` (tiktok) at
`last_checked 2026-10-07 12:48:20`, consistent with a row whose UPDATE never lands.

## Not my lane

No code fix was pushed from this seat (audit-only; code changes go through the owner's PRs).
