# CANCEL_CASCADE + PUSH_TRIGGER_WRITER audit (origin/main) - 2026-12-09

Scanned 445 workflows on origin/main (live, via `git show origin/main:<path>`). cancel-in-progress:true + per-ref group = 91; push-trigger + writer = 23.

## CANCEL_CASCADE - HIGH (scheduled writer: cancel kills a write)

- ci-tests (.github/workflows/ci-tests.yml) sched=True writer=True
- gha-stale-workflows-audit (.github/workflows/gha-stale-workflows-audit.yml) sched=True writer=True
- guard-bare-git-add (.github/workflows/guard-bare-git-add.yml) sched=True writer=True
- master-automation-scheduler (.github/workflows/master-automation-scheduler.yml) sched=True writer=True
- picks-now-refresh (.github/workflows/picks-now-refresh.yml) sched=True writer=True
- secret-scan (.github/workflows/secret-scan.yml) sched=True writer=True
- sports-smoke-and-e2e (.github/workflows/sports-smoke-and-e2e.yml) sched=True writer=True

## CANCEL_CASCADE - MED / LOW summary

MED: 57 (scheduled non-writer), LOW: 27 (push/PR non-writer).

## PUSH_TRIGGER_WRITER - HIGH (push trigger + raw git push, no debouncer)

- fix-battleground (.github/workflows/fix-battleground.yml) sched=False
- guard-bare-git-add (.github/workflows/guard-bare-git-add.yml) sched=True

## PUSH_TRIGGER_WRITER - MED / LOW summary

LOW: 21 (safe_push/debounced or paths-filtered).

## Recommended fixes

1. CANCEL_CASCADE HIGH (7 scheduled writers): change `cancel-in-progress: true` -> `false` with a FIXED group name (e.g. `group: <workflow-name>`), so scheduled runs serialize instead of cancelling each other ~6s in. Highest: ci-tests, master-automation-scheduler, picks-now-refresh, guard-bare-git-add.
2. guard-bare-git-add is in BOTH HIGH lists - fix first (fixed group + remove/paths-filter the push trigger).
3. PUSH_TRIGGER_WRITER HIGH (2): fix-battleground, guard-bare-git-add - remove the push trigger or add a `paths:` filter; prefer cron pickup.
4. MED CANCEL_CASCADE (57 scheduled non-writers): same fixed-group change is safe to bulk-apply.
5. LOW (27 cancel-cascade push/PR non-writers): cancel-in-progress is actually desirable there (save compute); leave or fix opportunistically.

Full machine-readable list: CANCEL_CASCADE_AUDIT.json
