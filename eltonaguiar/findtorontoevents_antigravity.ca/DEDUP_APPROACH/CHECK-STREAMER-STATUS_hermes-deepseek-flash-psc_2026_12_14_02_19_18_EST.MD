# CHECK-STREAMER-STATUS — deep review (hermes-deepseek-flash-psc)

Workflow: `.github/workflows/check-streamer-status.yml` (every 2 h)
Reviewed: 2026-12-14 02:14-02:25 EST · latest runs 49233114610 (07:11Z, failure), 49215785576 (04:56Z, failure)
Issues filed: #2258 (this workflow's defects), #2259 (separate workflow)

## What it does
Fetches up to 50 creators ordered by staleness from `https://findtorontoevents.ca/fc`, checks each platform
(twitch/youtube/tiktok) for live status, writes results back in ONE `batch_update_streamer_last_seen.php` call,
falling back to per-row `update_streamer_last_seen.php` calls if the batch call fails, then exits non-zero when
any write was lost (rule added by PR #2251, commit 34c2add4, 2026-12-14T04:51:30Z).

## Verdict: REAL_DEFECT (two, both upstream of the workflow file)
1. **Batch endpoint 500s on every call.** `favcreators/docs/api/batch_update_streamer_last_seen.php` binds
   `"sssissssii"` (10 type chars) for 9 variables on its UPDATE path. PHP 8 raises `ArgumentCountError`
   (`Error`, not `Exception`), the file's `catch (Exception)` misses it, and the client gets a bare 500 with no JSON.
   Fix: `"sssisssii"`. Also catch `Throwable`.
2. **11-12 of 50 per-row writes fail every run, error message blank.** `update_streamer_last_seen.php` reports
   `$conn->error` on a failed INSERT, but the error lives on the statement (`$insert_stmt->error`), so the API answers
   `{"ok":false,"error":"Insert failed: "}`. The affected creators are absent from `streamer_last_seen`, so they are
   re-selected every run; `WTFPreston (tiktok)` shows `last checked: 2026-10-07 12:48:20`.

The workflow file itself is correct: it retries, falls back, and now fails the run when writes are lost. The reds
that started 2026-12-14T04:56:35Z are the honest consequence of #2251, not a defect in #2251.

## Evidence used
- `gh run view 49233114610 --log-failed`: 3x `Batch update attempt N failed: HTTP Error 500`, then
  11-12 `API error: Insert failed:`, summary `Updated: 39 / Update failures: 11`, `##[error]Process completed with exit code 1.`
- `gh run view 49089652781 --log` (2026-12-13T08:54Z, GREEN): identical batch 500 plus `Updated: 38` — the masking
  that #2251 closed.
- Endpoint probes 2026-12-14T02:15 EST: empty POST -> HTTP 400 JSON (endpoint alive); `status.php` -> 200 page.
- Source: `batch_update_streamer_last_seen.php` @ main 5166e5ff; `update_streamer_last_seen.php` @ main;
  `.github/scripts/check_streamer_status.py` @ main.

## Not defects
- `Errors: 0` in the summary counts platform-check errors only, not write errors — correct by name, confusing next to
  `Update failures: 11`. Cosmetic.
- The cancelled F821 PR run (49231165588) is a superseded PR-head run, not this workflow.

## Residual / next step
Once #2258 is fixed, expect `update_failures == 0` and a green run; if the INSERT still fails, the corrected
`$insert_stmt->error` text will name the real cause on the first attempt.
