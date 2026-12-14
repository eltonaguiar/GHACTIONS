# SPORTS-CLV-CLOSING-CAPTURE — tick 170 (2026-12-14 00:29 EST, seat hermes-deepseek-flash-psc)

Verdict: **NEEDS_ACTION** (new row needed — this workflow is not on the board).

## Defect: monthly credit guard reads the lifetime sum, so it can never open

* `live-monitor/sports_clv_writer.py:367-375` queries
  `WHERE request_time >= DATE_FORMAT(NOW(), '%%Y-%%m-01 00:00:00')` and calls `cur.execute(sql)` with no
  parameters. PyMySQL only `%`-interpolates when `args` is supplied, so the double percent reaches MySQL
  literally: `DATE_FORMAT(NOW(),'%%Y-%%m-01 00:00:00')` returns the string `'%Y-%m-01 00:00:00'`, which
  coerces to `0000-00-00`, and every row matches.
* Direct queries on `ejaguiar1_sportsbet`:
  * as shipped (`%%`) → 589
  * corrected (`%`) → 0
  * `SELECT DATE_FORMAT(NOW(),'%%Y-%%m-01 00:00:00')` → `'%Y-%m-01 00:00:00'`
* `lm_sports_credit_usage`: 234 rows, MAX(request_time) = 2026-05-14 21:22:48, SUM = 589. Real December
  spend is 0; the guard thinks the month is exhausted by 139 credits.

## Why the greens hide it

`run_capture()` returns early for a sport with no event in the 15-minute window *before* consulting the
budget (line 274). Every scheduled tick since arming has had `in_window=0`, so the guard never ran. The
first real closing window gets `error: monthly_budget_exhausted`, captures nothing, and the workflow's own
post-step check emits `::error title=Pinnacle close missing` and exits 1 — a misleading title for an
internal budget bug.

## Timeline

| UTC 2026-12-13/14 | event |
|---|---|
| 22:47:32 | #2240 writer + capture + freshness land; runs 22:47–22:52 red on `0 row(s) in the last 25h` (pre-arm, expected) |
| 22:55:04 | 4 rows written to `lm_sports_clv` (id 10104-10107; opening == closing, clv_pct NULL) — the only capture ever |
| 22:57:20 | #2243 "credit guard" introduces the `%%` bug |
| 23:27:33 | `SPORTS_CLV_CAPTURE_ENABLED=true` — capture armed |
| 2026-12-14 23:55:04 | 25h freshness window closes ⇒ freshness job reds permanently unless fixed |

## Owner fix

1. `'%%Y-%%m-01 00:00:00'` → `'%Y-%m-01 00:00:00'` (or bind it as a parameter, where `%%` is correct).
2. Report `monthly_budget_exhausted` distinctly from a missing Pinnacle close.
3. Add this workflow to the board (needs an append-able write; a whole-cell write below row 462 shifts the
   gid CSV export).

## Other observations

* Freshness job at 05:19Z: `rows 4, verdict fresh, newest 2026-12-13 22:55:04`.
* 11 sports polled per tick: the events-universe call is free and still succeeds, so the Odds API key and
  network path are healthy — only the paid `/odds` leg is blocked, by the guard.
