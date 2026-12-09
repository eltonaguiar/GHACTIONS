# Review stub — alpha-suite-daily-refresh.yml (UNVERIFIED)

**State:** NOT REGISTERED / 0 runs confirmed. Local file exists only as `alpha-suite-daily-refresh.yml.disabled`.

## Evidence (2026-12-09)
- `gh api .../actions/workflows/alpha-suite-daily-refresh.yml` → **404 Not Found** (no workflow id/state).
- `gh api .../actions/workflows/alpha-suite-daily-refresh.yml/runs?per_page=1` → **404 Not Found** (no runs endpoint, i.e. never registered under this name — unlike deleted workflows, which retain runs).
- Local: `.github/workflows/alpha-suite-daily-refresh.yml.disabled` present; no `.yml` version.

## YAML facts (from .disabled file)
- `on`: schedule `35 21 * * 1-5` (weekdays after US close) + `workflow_dispatch` (optional step input).
- Job `alpha-refresh`: `timeout-minutes: 30`; curl-driven steps against `findtorontoevents.ca/findstocks/api` (setup/macro/fundamentals…).

## Why 0 runs
The `.yml.disabled` suffix: GitHub only registers workflows ending `.yml`/`.yaml`, so this file never fired its cron. Not `disabled_manually` — never registered.

## Disposition: KEEP DISABLED
Leave as `.yml.disabled` (intentional off-switch). To run even manually it would have to be renamed back to `.yml`, which would also re-arm the weekday cron — do that only if the Alpha Suite refresh is wanted again.
