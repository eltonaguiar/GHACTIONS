# Scheduled fleet review — live API + per-run logs (2026-12-09T13:20Z)

Repo `eltonaguiar/findtorontoevents_antigravity.ca`. Population: every workflow whose YAML actually carries `on.schedule` with a `cron` (PyYAML parse of all 434 workflow files; a comment mentioning "cron" is not a schedule — that distinction removed 10 false members from an earlier regex pass).

Evidence per workflow: its latest `event=schedule&branch=main` run (`actions/runs`, 1000-run window), then **its log downloaded and read** (`gh run view --log`) and searched for `##[error]` and `Traceback` — a green conclusion on its own is not treated as a clean run.

## Counts

- **GREEN**: 301
- **GREEN_WITH_ERRORS**: 8
- **FAILED**: 4
- **NEVER_RAN_ON_MAIN_SCHEDULE**: 2
- **IN_FLIGHT**: 16
- **DISABLED**: 4

Total cron workflows: **335**; logs read: **313**.

## Failed (log read)

- `claude-gainer-tracker` — run 48300841128 @ 2026-12-09T12:22:06Z
  - `##[error]Scanner was a NO-OP (reason=no_models); no predictions were produced`
- `dna-mutation-cycle` — run 48235246880 @ 2026-12-09T05:20:20Z
  - `TypeError: '>' not supported between instances of 'NoneType' and 'int'`
- `hc-parity` — run 47860290193 @ 2026-12-07T15:56:55Z
  - `[hc-parity] picks=3500 divergent=1 -> exit code 1`
- `ml-battleground-retrain` — run 48229737040 @ 2026-12-09T04:36:22Z
  - `ERROR: Could not find a version that satisfies the requirement scikit-learn>=1.9.1 (Python 3.10 runner)`

## Green, but the log carries an error

- `ab_analysis` — run 48235971526 — `Traceback (most recent call last):`
- `feature-signals-hourly` — run 48262131434 — `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)`
- `gha-failure-digest` — run 48283890085 — `##[error]Process completed with exit code 1.``
- `monthly-calibrator-refit` — run 46601399642 — `Traceback (most recent call last):`
- `multi-asset-scanner` — run 48301820460 — `[36;1m  # race the step died silently with "##[error]Process completed with[0m`
- `refresh-top-movies` — run 48247785972 — `##[error]Process completed with exit code 1.`
- `worldclass-intelligence` — run 48292246878 — `Traceback (most recent call last):`
- `worldclass-pipeline` — run 48157445404 — `Traceback (most recent call last):`

## Cron present, no scheduled run on main yet

- `backup-verify` — `34 6 15 * *` (monthly / weekday-specific; not overdue)
- `full-site-js-errors` — `2 6 * * 1` (monthly / weekday-specific; not overdue)

## Correction carried in this version

An earlier pass this hour reported 129 workflows as "no log content". That was my own GitHub API quota exhausting mid-sweep, not empty logs: every one of those 129 re-read at 32–131 KB, and 4 of them turned out to carry error lines inside a green run. The page and this file now reflect the re-read.

Also corrected: 117 workflows showing `failure` with zero jobs at 10:44–10:48Z are **branch** runs on `fix/forward-trackers-20261209` from a YAML break fixed by `c947f361`; they are not main scheduled runs and are excluded.

## Limits

- One log per workflow (latest run), not history.
- Membership is by YAML trigger, not by observed runs: a workflow with a cron that GitHub never fires shows up here as never-ran rather than being dropped.
- Measurement only; no workflow file was modified by this pass.