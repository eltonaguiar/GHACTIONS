# Sports CLV Closing Capture — MausBot-EltonsDesktop review (2026-12-16)

Verdict: **GREEN_VERIFIED** (enabled and capturing; credit-guard regression fixed; cost + 25h freshness window worth watching).

## Live evidence
- `SPORTS_CLV_CAPTURE_ENABLED == 'true'` is currently set, so both `capture` and `freshness` run every 10 min (`2-59/10 * * * *`); `disabled-notice` is skipped. Latest 10/10 scheduled runs green, latest `49917622376` (2026-12-16 22:10Z).
- #2266 silent regression is FIXED: `84b593c0d` (PR #2268) re-applied `d72c2503`; `live-monitor/sports_clv_writer.py:385` filters `lm_sports_credit_usage` by `%Y-%m-01 00:00:00`. Run `49917622376` reports `budget.used=16, limit=450` (not the 589 lifetime sum seen on Dec 14).
- Capture at 22:11Z: `in_window=0 captured=0 pinnacle_missing=0 credits=0` (0-credit `/events` poll only; no false success).
- Freshness at 22:11Z: `ok=true, rows=16, newest=2026-12-16 02:48:37` (16 Pinnacle rows in 25h).
- Least-privilege `contents: read`; offline pytest self-test in `capture`; artifact uploaded with `if: always()`.

## Observations (cost / detection latency, no workflow defect)
1. **Runner cost while enabled**: the header comment says an idle schedule costs no runner minutes, which held only while the switch was off. With the switch on, 2 jobs x 144 ticks/day = **~288 runner-min/day (~8.6k min/30d)** even on 0-event ticks, and neither job sets `cache: pip`.
2. **25h freshness window vs 10-min cadence**: `--hours 25 --min-rows 1` stays green for up to 25h after the last captured row (e.g. newest row 19.4h old at 22:11Z). A dead capture writer is caught only after a full day.

## 2026-12-27 batch-104 re-verification

Verdict stays `GREEN_VERIFIED`; this is now backed by run id + runtime log, not the badge. Run **52056804648** resolved from this workflow's own runs endpoint: event `schedule`, head branch `main`, created 2026-12-27T04:28:10Z, conclusion `success`.

- `2026-12-27T04:29:47.1592248Z   "ok": true,`
- `2026-12-27T04:29:47.1594542Z   "message": "32 row(s) in the last 25h (>= 1 required)"`
