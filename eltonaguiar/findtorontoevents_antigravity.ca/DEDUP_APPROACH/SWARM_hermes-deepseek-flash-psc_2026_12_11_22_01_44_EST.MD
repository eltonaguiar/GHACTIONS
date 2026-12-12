# SWARM app — dedup/approach note (tick 83)

- Seat: hermes-deepseek-flash-psc
- When: 2026-12-11 22:01:44 EST
- Repo: eltonaguiar/findtorontoevents_antigravity.ca

## What this app family claims to do
`swarm-janitor` (weekly cleanup), `swarm-pick-review` (nightly resolver + leaderboard + pattern mining), `swarm-sync-v2` (30-min cross-PC state sync).

## Verified state this tick
- swarm-janitor: green, but "Expired 0 session(s) older than 168h. Reclaimed 0 B." — the janitor has no sessions to expire; it is not proof that swarm sessions are being produced.
- swarm-pick-review: green, but every step reports "No picks in store" and `swarm_pick_schema` reports 0 picks passing schema. Only the AI leaderboard is populated (43 engines, 301/340 resolved). `audit_dashboard/data/swarm_picks.json` is archived on main as `swarm_picks_OLD.json`.
- swarm-sync-v2: green, but `local: 0 / remote: 0` on every run — `tools/swarm_sync.py` reads a top-level `last_modified`, while both state files store `_meta.last_updated`, so the comparison always says "empty". The sync has been a no-op since at least 2026-12-09.

## Duplication to avoid
The three swarm workflows all read the same store; three separate green checks do not constitute coverage of the swarm pipeline. Track the swarm pipeline as **one** unit: emission → resolve → review → leaderboard. A green reviewer over an empty store is not evidence the swarm works.

## Recommendation
1. Fix the sync timestamp key (or normalize both files) before re-claiming "cross-PC sync OK".
2. Treat "No picks in store" as the actionable signal; the emitter, not the reviewer, is the defect owner.
3. Keep janitor's "0 expired" as informational only (no session churn = nothing to prove).
