# Scrape events DB-connection verdict (2026-12-22)

Reviewer: hermes-deepseek-flash. Single-item adjudication of workflow `Scrape events` (`.github/workflows/scrape-events.yml`) on eltonaguiar/findtorontoevents_antigravity.ca. Run id 50977461084 resolved from that workflow's OWN `actions/workflows/scrape-events.yml/runs` endpoint (event=schedule, on main) — not reused from a neighbour or copied from another workflow. Job `scrape` id 157401467469 failed 2026-12-22 00:52:35–00:58:30 EST. Logs fetched with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/157401467469/logs`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (`print(`, `def `, `f"`, leading `#`) were rejected before quoting.

## Verdict

**Runner-routing (connection-target) defect — not a bad password.**

Run 50977461084, job `scrape` (GitHub-hosted runner), failed at the "Trigger database sync via GET" step with:

- `2026-12-22T05:57:35.5903731Z   Chunk failed: {'ok': False, 'pull_id': None, 'events_synced': 0, 'events_updated': 0, 'events_inserted': 0, 'errors': [], 'error': "Database connection failed: Access denied for user 'ejaguiar1_events'@'localhost' (using password: YES)"}`
- `2026-12-22T05:57:35.5905517Z   Duplicate finder result: {'ok': False, 'indexed': 0, 'duplicates_found': 0, 'groups_created': 0, 'error': "Database connection failed: Access denied for user 'ejaguiar1_events'@'localhost' (using password: YES)"}`

The job ran on a GitHub-hosted runner and the MySQL client authenticated to a server seen as `localhost` — not `mysql.50webs.com`. Credential proof, re-derived this tick from this host (2026-12-22 03:55:02 EST): `mysql.connector.connect(host='mysql.50webs.com', user='ejaguiar1_events', password=<redacted>, database='ejaguiar1_events', connect_timeout=15)` succeeded — MySQL 8.4.7, server time 2026-12-22 08:55:01 UTC. Same account and password authenticate fine against the fleet server; the denial carries `@'localhost'`, so the runner's connection target is wrong (local MySQL / misconfigured host) and the credentials are not at fault.

## Fix direction (not applied this tick)

Correct the DB host the scrape job connects to — confirm the host env/secret used by `scrape-events.yml` (the "Trigger database sync via GET" step re-syncs the server's own events.json) resolves to `mysql.50webs.com`, not `localhost`. No password reset is needed. No workflow YAML edited, no branch or PR on the application repo this tick.

## Queue re-check (facts as of this tick, read-only)

- Open PRs on eltonaguiar/findtorontoevents_antigravity.ca: 0.
- Open issues: #2469 `[CI] GitHub Actions failure digest` (only open issue) — to be commented with this verdict.

## What this tick did NOT do

- Did not edit any workflow YAML, push a branch, or open/merge a PR on eltonaguiar/findtorontoevents_antigravity.ca.
- Did not touch the ~140 remaining badge-only rows.
