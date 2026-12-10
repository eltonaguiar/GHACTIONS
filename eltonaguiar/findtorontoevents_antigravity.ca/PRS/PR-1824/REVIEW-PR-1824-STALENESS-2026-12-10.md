# PR 1824 staleness check — do not merge wholesale

Reviewed 2026-12-10 10:03Z, PR head `b44b6f15d2b19b5099b80de166c76fbada7aef2a`, base `d4f8d44b2`.
Review only; nothing merged or closed.

## Quantified state

- `compare/main...b44b6f15d` → `status: diverged`, **ahead_by 50, behind_by 13,382**.
- 129 files, +27,835/−168; GitHub reports the PR `dirty` (conflicts), no head checks.
- Last update 2026-12-10 03:46Z; base predates roughly three weeks of main.

## Why it must not be merged as-is

The PR edits shared, heavily-changed workflow files. Main has moved since its base:

| file | last change on main |
|---|---|
| `.github/workflows/audit-dashboard.yml` | 2026-12-10 10:01Z (PR #1964, merged) |
| `.github/workflows/alpha-engine-live.yml` | 2026-12-09 16:04Z |
| `.github/workflows/copy-trader-intelligence.yml` | 2026-12-09 16:04Z |

Resolving its conflicts by taking the PR side would silently revert newer fixes (including the
audit-dashboard research-tree cutoff fix merged at 10:01Z). The sidecar concern in
`REVIEW-PR-1824-AUDIT-SIDECAR-2026-12-10.md` (making the DB health check fatal before the
dashboard build) still stands and is a design decision the author should make explicitly.

## Recommendation

Close or rebase this PR and split it by concern into small PRs against current `main`:

1. Workflow-only changes (one PR per workflow, each with its own run evidence).
2. Documentation-only files (`METHODOLOGY.md`, `GHACTIONS/DEDUP_APPROACH/*`, `memory/*`,
   `github-actions-review/*`) — no runtime risk, but also stale.
3. `reports/forward/*` and generated artifacts — regenerate from current tools rather than
   merging three-week-old outputs.

Routine notes and outbox records in the PR are already superseded by the GHACTIONS corpus and
COMS; keeping them in a giant branch adds no value.
