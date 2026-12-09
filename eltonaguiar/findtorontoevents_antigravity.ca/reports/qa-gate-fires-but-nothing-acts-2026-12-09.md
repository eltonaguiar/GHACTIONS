# The QA gate fires; nothing acts on the fire — measured 2026-12-09 (wakeup 162)

`qa-gate-that-gates-nothing-2026-12-09.md` established that nothing *consumes* the QA verdict.
`consumer-claims-retested-2026-12-09.md` confirmed `qa_market_validation.json` has no reader.
Both are about the wiring. This note adds the measurement those two did not make: **the gate is not
silent — it fails regularly — and the publish path still publishes.**

## What the gate actually does today

| measurement | value | how |
|---|---|---|
| runs sampled | 40 | `/actions/workflows/{id}/runs?per_page=40` |
| conclusions | 34 success, **5 failure**, 1 in progress | same |
| median duration | **8.9 min** | run_started_at → updated_at |
| window | 2026-12-08T08:22Z → 2026-12-09T15:12Z (~31 h) | same |
| scheduled cadence | `2 * * * *` (hourly) | stored workflow.yml |
| its producer | `picks-now-live-pnl`, `17 * * * *` (hourly) | stored workflow.yml |

So the cadence is correctly paired: the file is regenerated at :17 and validated at :02 on the next
hour. The cost is real (≈8.9 min × ~24/day ≈ 210 min/day) but it is not a cadence defect — a file
that changes hourly is validated hourly.

## The part that matters

Five of forty runs are RED. Each of those is the ledger finding priced-PnL evidence that does not
reconcile. The committed verdict file on main (`audit_dashboard/data/qa_market_validation.json`,
2,008 B) shows what survives a green run: `generated_at 2026-12-09T14:19:55Z`, `flags: []`,
`n_picks`, `by_class`, `flag_counts`, `snapshot_age_minutes`.

Consequence: a RED run does not commit a file, so the committed artefact keeps describing the last
green run, and `audit-dashboard.yml` has no `needs:`, no `workflow_run` and no read of this file.
The pipeline is therefore **fail-open by construction**: the more often validation fails, the more
confidently the committed verdict reads "fine".

## What would make the gate a gate

1. **Cheapest, verifiable:** in `audit-dashboard.yml`, before the FTP step, read the committed
   verdict and annotate the job with its age and flag count. Makes RED visible where publishing
   happens, changes nothing else. (An annotation alone is still documentation — see the caveat below.)
2. **Correct:** fail the deploy when `flags` is non-empty or `generated_at` is older than N hours,
   with a repository variable as the explicit override. This is what the workflow header already
   promises ("Fails the build to stop unvalidated PnL from reaching the dashboard").
3. **Why this was not done here:** `audit-dashboard` runs 63–125 min with a 145-min cap and is the
   only publisher of `/audit`. Blocking it on a network-flaky validator risks freezing the site for
   a condition that a human should adjudicate. That is an owner's policy call, not an audit fix, so
   this note records the mechanism and the evidence instead of changing publish behaviour.

## Corrections to earlier corpus claims

* "qa-market-validation has no consumer — 2,177 min hourly writing one overwritten JSON" (earlier
  cycle). The **workflow** is a real gate that fails 12.5 % of runs; the **file** is unread. The
  earlier sentence conflated the two. `picks_now_live_pnl.json` — the thing it validates — is read
  by `tools/ftp_deploy_picks_now.py`, `tools/live_pnl_tracker.py` and `tools/qa_ledger.py`.
* "2,177 min" is from the usage export over a longer window; the 31-hour sample here is 417 min over
  40 runs, i.e. ~200–210 min/day. Both can be true; quote the window with the number.
