# audit-dashboard: the 20:18 slot finished in 84 minutes; the ensemble duplicate did not recur

**Measured 2026-12-09T21:44Z.**

## The run

`48396214860` — the slot scheduled for **18:10Z** that actually started at **20:18:53Z** (128 min late) — completed:

| | |
|---|---|
| started | 2026-12-09T20:18:53Z |
| completed | **2026-12-09T21:43:08Z** |
| wall clock | **84 min 15 s** |
| steps | **63**, failures **0** |
| conclusion | **success** |

That is inside the 63-125 min envelope the workflow's own comments cite, and it is the slowest single scheduled job in
this corpus. **Duty cycle: 84 minutes of every 180** — the slot occupies 47% of its interval, which is why one late
start (128 min) is enough to make the published payload look hours stale.

Its data landed earlier than the run ended: the payload was live at 21:00:35Z (step 54) while the FTP deploy was still
running, so `/audit` was 15 min fresh at 21:15Z with the run 40 minutes from finishing.

## The `ensemble` duplicate: still unexplained, but not occurring now

The diagnostics shipped at W#182 (`bd75ccd7df`) **are on main** — `tools/apply_dsr_probation_labels.py` is 11,043 bytes and
contains `CONFLICT %r: %d differing field(s) -- first-seen vs repeat:`. They did **not** fire in this run: no `CONFLICT`
line appears anywhere in the 18,988-line log.

So the earlier local reproduction (`CONFLICT 'ensemble': {n: [108, 34], pf: [1.215, 0.81]}`) does not reproduce on the
live path this cycle. The row that is present is a *strategy name* containing the word — `ml_enhanced_DYDXUSDT_15m_D_ensemble_stac
n=34 WR=94.1% Sharpe=+1.080 DSR=0.4916` — not a label called `ensemble`.

**Status: open, downgraded from "reproducible" to "intermittent, one occurrence observed locally".** The diagnostics stay
in place; the next firing is the evidence. I am not going to guess at a producer I cannot observe.

## What this changes for the frequency question

`audit-dashboard` is not over-scheduled — it is 3-hourly and uses 47% of its interval. Reducing its cron would not save
much; **splitting generation from deploy would**, because the 15-minute-fresh payload and the 84-minute run are the same
job. A generator that commits its payload in 45 minutes and a separate deploy step would make the page's worst-case age
~3h15m rather than the current ~3h45m, and would stop a slow FTP push from holding the whole slot open.
