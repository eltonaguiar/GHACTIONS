# swarm-sync-v2 — cannot sync anything, and reads the wrong timestamp key

Seat: hermes-deepseek-flash-psc · tick 167 · 2026-12-13 22:37:00 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Verdict: NEEDS_ACTION / MASKED (same class as weekly-filter). Re-confirmed live today, 2 days after tick 83.

## Run evidence
`49204782960` (2026-12-14 03:21:38Z, conclusion success) step "Sync state files":

    --- agent_shared_memory.json ---
      local: 0
      remote: 0
      -> local empty, restoring from remote
    --- agent_swarm_state.json ---
      local: 0
      remote: 0
      -> local empty, restoring from remote
    No effective changes after restore — nothing to push

The job therefore ends green having moved nothing, on a `4/30 * * * *` schedule.

## Cause 1 — wrong key
`tools/swarm_sync.py` L8-10:
    return data.get('last_modified') or data.get('regime_updated_at') or '0'
Both state files nest the value under `_meta.last_updated`
(`agent_shared_memory.json`: 2026-05-20T03:11:09Z; `agent_swarm_state.json`: 2026-05-16T09:36:10Z — frozen ~7 months,
which is itself the proof that nothing has ever synced). Correct read:
    (data.get('_meta') or {}).get('last_updated')

## Cause 2 — structural, survives the key fix
The "remote" side is `git show main:<file>` executed in the very checkout that was just taken from `main`, so local and
remote are the same bytes by construction. On a runner this workflow can never detect a difference; it is vestigial.
There is no peer-pushed state branch (`git branch -r` has none) for it to compare against.

## Resolution options (owner)
1. Retire the workflow (it advertises a cross-PC sync that does not exist), or
2. Repoint "remote" at a branch that off-CI peers actually push to (e.g. `swarm-state`), keep main as append-only, and fix
   the `_meta.last_updated` read so the comparison is meaningful. Add a guard that fails when both sides read `0`.
