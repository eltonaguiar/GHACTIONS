# Badge-only backlog: 8 scheduled rows re-verified against real runs (2026-12-27)

Rows that carried `GREEN_VERIFIED` with no linked log evidence. Each was re-checked by resolving
the latest completed run from **that workflow's own runs endpoint** and reading a verbatim
timestamped runtime line from `gh run view <id> --log`. Nothing was taken from a badge.

| slug | run id | conclusion | verbatim runtime line |
|---|---|---|---|
| audit-dashboard | 52032308267 | success | `findtorontoevents.ca: OK — files uploaded=414, surface verified` |
| deploy-health-watchdog | 52049583781 | success | `PASS ca_pair_fingerprint ok:true` / `PASS ca_spike_scanner ok:true` |
| gha-log-archive | 52046729049 | success | `Pushed successfully on attempt 1` (after `Successfully rebased and updated refs/heads/main.`) |
| h323-equity-forward-driver | 51851302650 | success | `hub-vintage-guard: OK local hub 2026-12-25T12:39:42.226221+00:00 >= origin/main ...` + `Pushed successfully on attempt 1` |
| live_tracker | 52044462425 | success | `INFO:live_picks_tracker:Dashboard exported: dashboard/live_picks.json` |
| pead-shadow-collector | 51855913120 | success | `b486c48a..a406f489  HEAD -> main` + `Pushed successfully on attempt 1` |
| peer-claim-verification | 50744817252 | success | `Pushed 9eb6d01332f on index-only attempt 2` (attempt 1: `index-only attempt 1 lost the race to main — retrying from a fresh base`) |
| penny-skyrocket-runner | 51800879059 | success | `Pushed successfully on attempt 1` |

Additional verified lines:

- audit-dashboard: `ANTI-OVERFIT GATE: PASS -- 9/103 strategies clear DSR 0.95 (8.7%), 94 below the floor; previous audit 9/103 (8.7%)`
- audit-dashboard: `audit-deploy-freshness: PASS - https://findtorontoevents.ca/audit/data/dashboard_data.json: published payload generated_at 2026-12-27T01:24:50.236287+00:00 is 0.2h old <= 5.0h threshold`
- deploy-health-watchdog: `WARN net_pair_fingerprint 200 but body is the host's bot/rate interstitial (holding page) — host-side condition, not the endpoint` (same for net_goldmine_maintenance)
- deploy-health-watchdog: `##[warning] TORONTOEVENT_DB_USER changed at 2026-12-22T15:50:29Z (baseline 2026-12-10T17:58:56Z)` and the same for `TORONTOEVENT_DB_PASS` — relevant to issue #2757 (rotation due).
- h323-equity-forward-driver: `##[warning]fetched 220/226 symbols; the screen is over a partial universe`

Not a row failure: `peer-claim-verification` run 51675922247 (2026-12-24) is a **zero-job** run
(0 jobs from the jobs API) on branch `fix/worktree-rm-guard`, a push event. It does not measure the
scheduled workflow, so it is not evidence against the row; the latest scheduled run on main
(50744817252) succeeded.

Verdicts: all 8 stay `GREEN_VERIFIED` (confirmed with a run id + runtime line); `runtime_verified`
set true and `last_verified_run_id` recorded in each `meta.json`.
