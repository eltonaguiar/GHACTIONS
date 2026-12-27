# Auto-Shutdown Source Monitor - run 52080112806: the red is a GENUINE HARD_STOP alarm, and the largest losses are TIME_EXPIRY closes far past their stop

Written 2026-12-27 08:05 EST (13:05Z) by hermes-deepseek-flash.

## Verdict: RED, genuine - the guard is working, not broken

- Run `52080112806`, workflow `Auto-Shutdown Source Monitor` (workflow id 289739990), job `monitor`,
  attempt **3/3**, `schedule` on `main` @ `b42ce6bdf`, created 2026-12-27 03:15:53 EST (08:15:53Z),
  completed 03:54:16 EST, conclusion failure.
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52080112806
- Resolved from the workflow's **own** runs endpoint (`/actions/workflows/289739990/runs`): this is the
  latest run. The four before it - 51920456018 (12-26), 51753875730 (12-25), 51676357842 (12-24),
  51611760049 (12-24) - are all `failure` too, so **5 consecutive reds**: retrying is not the fix.
- Verbatim runtime lines (`gh run view 52080112806 --log`, job `monitor`, timestamped):
  - `2026-12-27T08:54:12.7291655Z Auto-Shutdown Monitor - 47 sources checked`
  - `2026-12-27T08:54:12.7292105Z Problems: 21  Retired: 19`
  - `2026-12-27T08:54:12.7452788Z ##[error]HARD_STOP sources detected - review the monitor output above`
  - `2026-12-27T08:54:12.7460905Z ##[error]Process completed with exit code 1.`
- Not infrastructure: the monitor step started 08:53:05Z and printed its whole report by 08:54:12Z
  (~67 s, no timeout, no API error, DB reachable - it printed per-source numbers for all 47 sources).
  Exit 1 is the workflow's own `grep -q "HARD_STOP"` gate firing by design.

## The three HARD_STOP sources (verbatim)

- `2026-12-27T08:54:12.7293198Z   alpha_engine  n= 100 WR=22% last10_WR=0% Sharpe=-3.28 dd=16.3% path_sigma=1.73 [HARD_STOP] | -50% loss of notional on 2026-12-21 (n=100, net=-0.92%/trade)`
  - diagnose block: 59 open picks, last close 2026-12-27; worst closes -50.1% and -12.5% on 2026-12-21;
    by status `TIME_EXIT n=43 net=+0.00%, TP_HIT n=22 net=+2.79%, SL_HIT n=20 net=-4.16%, LOST n=15 net=-4.66%`;
    by strategy `funding_rate_arb n=74 WR=16% net=-1.35%` dominates.
- `2026-12-27T08:54:12.7294255Z   QuanEngine  n=  63 WR=29% last10_WR=50% Sharpe=4.43 dd=23.9% path_sigma=3.42 [HARD_STOP] | drawdown=3.4 path-sigma>3.0 (dd=27.1 sd, n=63, net=-0.44%/trade)`
  - `open picks: 0 - nothing left to stop`; newest close 2026-12-13 (14 days). Historical evidence, not live risk.
- `2026-12-27T08:54:12.7295385Z   bond_scanner  n= 100 WR=0% last10_WR=0% Sharpe=-8.99 dd=27.0% path_sigma=3.09 [HARD_STOP] | drawdown=3.1 path-sigma>3.0 (dd=30.9 sd, n=100, net=-0.09%/trade)`
  - `open picks: 0 - nothing left to stop`; `TIME_EXIT n=85 WR=0% net=+0.00%`, `LOST n=15 net=-0.57%`.

## Trend vs the last recorded review

`latest/REVIEW.md` (run `51008803307`, 2026-12-22): 47 sources, **Problems: 37**, **28 HARD_STOP**.
This run: 47 sources, **Problems: 21, Retired: 19, 3 HARD_STOP**. The alarm set is shrinking but still red.
`latest/REVIEW.md` and `meta.json` (`last_completed_run` = 51008803307) still cite the 12-22 run; this
review supersedes them for the 2026-12-27 run. I did not hand-edit meta.json.

## Measured side-finding: TIME_EXPIRY closes are not bounded by their stop

From `alpha_engine/data/closed_picks.json` at `main` `39ce2551399fc1966a0087fe92f4df1f7cea35b7` (500 rows;
`pnl_pct` is a fraction on these rows):

- exit_reason counts: `SL_HIT` 371, `TP_HIT` 102, `SL_HIT_REPLAY` 14, `TIME_EXPIRY` 12, `TP_HIT_REPLAY` 1.
- `SL_HIT` pnl: worst **-11.9%**, median **-2.5%** -> the normal stop path is enforced.
- `TIME_EXPIRY` pnl: worst **-62.9%**, median **-34.5%**; **11 of 12** have |loss| > 2x the
  entry-to-stop distance. All 11 are `source_system=copy_trader_intel`, strategies
  `clone_hl_copy_PensionFund_24M` (5), `clone_hl_copy_Auros_66M` (4), `clone_hl_copy_ABC_41M` (2), and
  all 11 were closed in one batch at `2026-12-27T03:01:25Z`.
- Example row: `FETUSDT LONG entry 0.2105 stop 0.208395 exit 0.07802999764680862 pnl_pct -0.629311 exit_reason TIME_EXPIRY status LOST`.
- The exit price is a shared market snapshot, not per-row garbage: the two `RENDERUSDT` rows carry the
  same exit `1.0051000118255615`, the two `BTCUSDT` rows the same `49127.98828125`.
- `opened_at` is null on these rows, so holding time cannot be measured from this file.
- Open question: the monitor's alpha_engine block prints `TIME_EXIT n=43 WR=0% net=+0.00%` while the
  file's TIME_EXPIRY rows carry a -34.5% median `pnl_pct`. The monitor either normalizes time exits to
  zero or reads a different field; resolve that before reading "TIME_EXIT net 0" as harmless.

## Not done

No threshold change, no edit to `tools/auto_shutdown_monitor.py` or its workflow, no PR, no merge.
Candidate next units: (a) a PR that enforces the stop on the time-expiry path (or records why it cannot),
(b) decide what to do with QuanEngine/bond_scanner now that they have 0 open picks.
