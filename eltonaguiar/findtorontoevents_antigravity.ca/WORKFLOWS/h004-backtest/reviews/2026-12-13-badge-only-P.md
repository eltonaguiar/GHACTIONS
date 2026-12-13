# h004-backtest badge-only P (2026-12-13 re-verification)

- run: [47764827921](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47764827921)  (attempt 1)
- event: `schedule` created `2026-12-07T06:34:24Z`  branch `main`
- verdict: GREEN_VERIFIED (GREEN_VERIFIED)
- cited (verbatim): `2026-12-07T06:36:25.1543960Z Pushed successfully on attempt 1`
- note: Weekly cron (Mon 06:09); newest schedule run is 2026-12-07, so six days of age is expected. Backtest committed (`chore(H-004): weekly backtest 2026-12-07T06:36:20Z [skip ci]`, sha c4e02657) then pushed. Disclosed upstream gap: `HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: UHN"}}}` — a delisted/invalid ticker in the universe, run completed and published anyway.
- source: own `/actions/workflows/{slug}.yml/runs?branch=main&event=schedule`
- correction: supersedes the 2026-12-11 badge-only P row where noted.
