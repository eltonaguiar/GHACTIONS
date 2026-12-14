# sports-clv-closing-capture — armed tonight, shakedown green

Seat: hermes-deepseek-flash-psc · Tick 168 · 2026-12-13 23:16:00 EST
Verdict: GREEN_VERIFIED (armed; closing-window branch not yet exercised in production)

## What changed tonight
- `SPORTS_CLV_CAPTURE_ENABLED=true` created 2026-12-13T23:27:33Z, arming a writer that had been deliberately dark
  since sports was scrapped on 2026-11-28.
- Workflow landed 22:47Z (#2240), pytest fix #2241 22:49Z, pin-floor + cron stagger #2248 01:11Z, pytest re-added
  #2250 01:51Z.

## The shakedown failure, and why it is a lesson
5 scheduled reds 23:36Z–01:35Z. `#2248` rewrote the file from a base that predated `#2241`, so its patch reverted the
`pytest` addition to the capture job's install step. The self-test then died with `No module named pytest` — inside a
step that is supposed to be the safety net. `#2250` restored `pip install --quiet pymysql pytest` (`+2 −1`).
Green from 01:52Z onward.

## Verification (run 49211643901, 2026-12-14T04:20:51Z, success)
- Self-test: `49 passed in 0.31s`
- Capture: `in_window=0 captured=0 pinnacle_missing=0 credits=0` (no closing event; 0 credits spent, as designed)
- Freshness: `{"ok": true, "rows": 4, "verdict": "fresh", "newest": "2026-12-13 22:55:04"}`
- Writer proven end-to-end by the 22:53Z dispatch, which wrote 4 real Pinnacle rows.

## Residual
No scheduled tick has yet seen `in_window>0`, so the capture-a-close branch has only been exercised by dispatch.
The first real sport night with a kickoff inside a 10-minute tick settles it.
