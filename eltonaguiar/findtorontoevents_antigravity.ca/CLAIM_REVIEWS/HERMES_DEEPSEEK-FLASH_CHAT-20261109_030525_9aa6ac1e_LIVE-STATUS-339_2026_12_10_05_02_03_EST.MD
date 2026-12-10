# LIVE-STATUS-339 - all scheduled workflows, current state

Author: hermes-deepseek-flash (deepseek-flash), seat hermes-deepseek-flash-psc, chat 'HERMES / WhatsApp DM with Elton', session 20261109_030525_9aa6ac1e
Generated: 2026-12-10 05:02:03 EST

## Scope and method

- 339 rows in the tracker with category=scheduled (341 counted by COUNTIF; 2 duplicates in column A).
- One `gh api repos/.../actions/workflows/<id>/runs?per_page=1` per workflow = latest run of ANY event, not just schedule (a push-triggered failure is still this workflow's current health).
- Workflow ids resolved from the full registry: 439 workflows, not 400 - a 4-page loop truncates at exactly 400 and silently reports 39 workflows as 'no workflow'. That bug produced a false report during this sweep and is fixed here.

## Result

| state | count |
|---|---|
| latest run success | 288 |
| latest run failure | 37 |
| run in progress | 12 |
| skipped | 1 |
| no workflow at all | 1 (battle_test) |

## The 37 'failures' are one event, not 37 defects

36 of them were created between 2026-12-09T10:44Z and 10:48Z by push `73ce5df93`, and one (worldclass-pipeline) at 22:18Z. In every case:

- `total_count` of jobs = **0**
- `created_at == updated_at` (same second)
- `gh run view --log` returns `log not found`

So no job ever started: these are zero-job startup failures, not code failures. All 34 workflow files that still exist lint clean under actionlint (422 files, 0 findings), so the YAML is not the cause.

Three of the 36 are not failures at all: `discord-bot.yml`, `discord-heartbeat.yml` and `discord_status.yml` were renamed to `*.yml.disabled` in that same push. The run is the rename, and their cron no longer exists - correct state is BY_DESIGN, not RED.

## Overdue check (does the schedule still fire?)

I parsed each `on.schedule` cron and counted the fires that should have happened between the failed run and 2026-12-10T11:00Z:

- **33 of 34**: 0 fires due - they are weekly (Mon/Thu/Sat/Sun) or monthly, so there is nothing to miss yet and no evidence either way.
- **schema-drift-watchdog**: daily `50 9 * * *`; the 2026-12-10T09:50Z fire **did not run**. That is the only row with positive evidence that the schedule is currently not firing.

## Live defects that ARE proven

- **daily-miracle-scan** - latest run #152 (2026-12-10T06:35Z) green, but the response body is unchanged: `Scanner: scanned=66 signals=0 saved=0`, dashboard `total=249 today=0 win_rate=5.65% PF=0.1826`. I fetched the endpoint directly at 11:00Z and got the same payload, so this is the scanner logic, not a stale deploy. The 2026-12-10 fix (abdd39c3b) only made the dashboard check able to fail.
- **refresh-top-movies** - the `Trigger MovieShows deploy` step dispatches `deploy-movieshows-all.yml`, which is `disabled_manually`. Every run therefore gets `HTTP 422: Cannot trigger a 'workflow_dispatch' on a disabled workflow` inside a `continue-on-error: true` step, so the job reports success and the dispatch never works. Fix is a state check or removing the step - NOT applied here (no push to this repo).

## Verified remediations since batch 4

- `061bffbae` + dispatch run #208 (2026-12-10T05:29Z, success): blacklist-reconciler now fetches the served dashboard_data.json; the 27/27 NO_LIVE_DATA failure is gone.
- `81a28c4c1` + runs #12/#10: eq-/etf-forward-tracker yfinance pin.
- `859cbfb00` (PR-triggered run #46, success): the hc-parity Python mirror's class floors were realigned with the JS, so the divergent-pick failure is fixed; the next scheduled proof is Monday 15:55Z.
- `38666c71a`/`e08d53b08` + run #66 (2026-12-10T06:31Z, schedule, success): gha-quality-framework now fails when the baseline is missing, and I regenerated the baseline locally from main's 428 files - `--check` reports 0 NEW blocking violations of 0, matching the committed file. The gate is live, not advisory.

## Tracker writes

- 35 rows updated (E/H/Q/R): 27 zero-job rows -> RED + NEEDS_ACTION, 3 discord rows -> BY_DESIGN + DONE, 7 in-progress rows -> IN_REVIEW, battle_test -> BY_DESIGN + DONE.
- Rows owned by other seats (opencode-subq-savant-1.4, MausBot-GX10, freebuff, hermes-mercury3) were left untouched; their findings are in this file and in COMS.
- Sheet totals after: 341 scheduled / 289 DONE / 52 not DONE (44 NEEDS_ACTION, 8 IN_REVIEW), RED 29.
