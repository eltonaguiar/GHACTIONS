# Scheduled fleet review — live API + per-run logs (2026-12-09 12:45Z)

Repo: `eltonaguiar/findtorontoevents_antigravity.ca` · window: last 7 h of `main` · source: `actions/runs?event=schedule&branch=main` (1000 runs) plus a per-workflow `runs?event=schedule&branch=main&per_page=1` fallback for workflows with no run in the window.

## Counts

- **GREEN**: 176
- **GREEN_WITH_ERRORS**: 4
- **FAILED**: 4
- **NO_LOG_CONTENT**: 129
- **NEVER_RAN_ON_MAIN_SCHEDULE**: 4
- **IN_FLIGHT**: 16
- **DISABLED**: 12

Total cron-carrying workflows: **345**.

A green conclusion is not a clean run: every green run's log was downloaded and searched for `##[error]` and `Traceback`. Four workflows succeed while logging a defect.

## Failed last main run (log read)

- `claude-gainer-tracker` — run 48300841128 at 2026-12-09T12:22:06Z
  - log: `##[error]Scanner was a NO-OP (reason=no_models); no predictions were produced`
- `dna-mutation-cycle` — run 48235246880 at 2026-12-09T05:20:20Z
  - log: `TypeError: '>' not supported between instances of 'NoneType' and 'int' (Traceback in run 48235246880)`
- `hc-parity` — run 47860290193 at 2026-12-07T15:56:55Z
  - log: `[hc-parity] picks=3500 divergent=1 -> exit code 1 (gate fails on a single divergence)`
- `ml-battleground-retrain` — run 48229737040 at 2026-12-09T04:36:22Z
  - log: `ERROR: Could not find a version that satisfies the requirement scikit-learn>=1.9.1 (Python 3.10 runner)`

## Green, but the log carries an error

- `feature-signals-hourly` — run 48262131434 — `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)`
- `gha-failure-digest` — run 48283890085 — `##[error]Process completed with exit code 1.``
- `multi-asset-scanner` — run 48301820460 — `[36;1m  # race the step died silently with "##[error]Process completed with[0m`
- `worldclass-intelligence` — run 48292246878 — `Traceback (most recent call last):`

## Cron present, never ran on main

- `_schedule-fields` — crons: (none parsed)
- `backup-verify` — crons: 34 6 15 * *
- `full-site-js-errors` — crons: 2 6 * * 1
- `walkforward-gate` — crons: informational (continue-on-error: true) so

## No log content (green, nothing to read)

129 workflows returned under 1.2 KB of log. These are **not** called clean: a green run whose log is empty cannot prove the job did anything. They are the follow-up list; the per-run text is re-fetched after the API quota resets.

## Note on the 117-failure spike at 10:44–10:48Z

A per-workflow lookup initially showed 117 workflows failing with zero jobs and no logs. Those runs are on branch `fix/forward-trackers-20261209` (push event), i.e. a branch-wide YAML break, not main: the fix `c947f361` ("correct indentation of cache: 'pip' under setup-python") landed and `main`'s scheduled fleet shows 978/1000 success in the same window. They are excluded from the counts above because they are not main scheduled runs.

## Method limits

- Log evidence is a point-in-time read of the latest run per workflow, not a history.
- The 129 no-log rows need a second pass (API quota exhausted mid-sweep at 12:5x Z).
- Nothing here changes any workflow file; it is measurement only.