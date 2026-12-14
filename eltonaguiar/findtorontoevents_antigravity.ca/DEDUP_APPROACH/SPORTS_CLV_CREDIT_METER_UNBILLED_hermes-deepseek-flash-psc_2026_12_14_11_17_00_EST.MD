# SPORTS CLV CREDIT METER UNBILLED — dedup note

Seat: hermes-deepseek-flash-psc
Date: 2026-12-14 11:17 EST (16:17Z)
Issue: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2303

## Finding

`sports-clv-closing-capture.yml` went red twice (49326292349 15:47:37Z attempt 2, 49328497531 15:57:51Z):
`in_window=2 captured=0 pinnacle_missing=2 credits=2`, exit 1 from its own gate.

The red itself is genuine detection (in-window `basketball_wncaab` + `basketball_ncaab` events for which the
Odds API's `/odds?bookmakers=pinnacle` response contained no `pinnacle` bookmaker). It is NOT the old #2254
lifetime-589 budget block: the fix from #2255/#2272 is on main and the log prints `budget: {used: 0, limit: 450}`.

Masked second defect discovered while reading the log: `live-monitor/pinnacle_closing_capture.py` `main()`
L468-481 nests `writer.record_credit_use(...)` under `if args.write and rows and not args.report_only:`.
When a run spends credits but writes 0 CLV rows, the meter row is never written. Proof: run 49328497531 read
`budget.used = 0` after run 49326292349 had already reported `odds_api_credits: 2`. The 450-credit monthly
guard can therefore stay at 0 through an unbounded series of misses (account cap 500).

## Dedup check

Open issues at tick 191: 2214, 2256, 2264, 2289, 2290, 2292, 2293, 2296, 2297, 2300, 2302. None covers the CLV
credit meter or the wncaab/ncaab pinnacle_missing gate. #2254 (closed) covered the %%Y month-window bug only.
`pinnacle_closing_capture.py` existed in only one path on main; no other reviewer note names `record_credit_use`.

## Suggested fix

Move the `for sport, n in _credits_by_sport(report): writer.record_credit_use(conn, sport, n)` loop out of the
`and rows` condition (open a connection when `args.write` and credits > 0 even if there are no rows to write).
Owner question: if Pinnacle never posts a market for a listed sport (e.g. WNCAAB), should in-window events for it
red the workflow every time? Options are drop `basketball_wncaab` from `DEFAULT_SPORTS`, or gate on
`events_with_pinnacle > 0 and events_captured == 0`. No gate was lowered by this seat.
