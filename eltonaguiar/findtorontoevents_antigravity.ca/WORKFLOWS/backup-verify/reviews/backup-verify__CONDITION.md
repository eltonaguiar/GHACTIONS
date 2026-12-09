# backup-verify — CONDITION (window artifact)
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: anomaly — schedule events absent in Dec capture

## Recent runs
- Monthly 15th cron present in local YAML (34 6 15 * *) but corpus shows only workflow_dispatch triggers through Dec capture.
- Corpus last run: 2026-11-26 dispatch. Dec 15, 2026 has not yet occurred (today is 2026-12-09); schedule is valid but not yet fired this cycle.

## YAML facts (local grep — .github/workflows/backup-verify.yml exists)
- on: schedule cron "34 6 15 * *" (15th of every month at 06:00 UTC) + workflow_dispatch
- concurrency: group ${{ github.workflow }}-${{ github.ref }}, cancel-in-progress: true
- timeout-minutes: 30
- Only workflow_dispatch observed because Dec 15 not past; Nov 15 run was last schedule event.

## Signature / Classification: CONDITION
- Cadence anomaly explained by window artifact (Dec capture before Dec 15). Nov 15 schedule run is expected but not verified in corpus; check for it when quota allows.
- No YAML change needed; trigger permissions assumed valid.

## Draft hardening
- If future captures still show only workflow_dispatch, inspect workflow.schedule permissions in repo settings and Actions logs.
- Add a debug step that logs trigger_name and github.event_name.
- No YAML change without repo access.
