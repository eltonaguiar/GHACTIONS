# Review: PR #2246 — fix: audit4-page deploy fail-fast + retry

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2246
- **Head:** `7b6c6e17`
- **Author:** eltonaguiar (owner). Reviewed 2026-12-14T00:30Z.

## Verdict
APPROVE direction, NOT merge-ready — coverage ratchet red.
Review-only; no merge action by reviewer.

## Change (1 file, .github/workflows/audit4-page.yml, +27/-15)
Fixes two deploy defects in the audit4-page reusable workflow:
1. empty FTP_* secret printed `::warning` and succeeded silently → now fails fast.
2. deploy retry semantics corrected.

## Checks (head 7b6c6e17)
`coverage ratchet (gating)` FAILURE (2 annotations) — the new fail-fast branches are
under-tested; restore coverage before merge. Remaining checks green/skipped.

## Actionable items
Add coverage for the empty-secret fail-fast path to clear the ratchet.
Review-only documentation.
