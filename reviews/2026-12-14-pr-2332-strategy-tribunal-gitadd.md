# Review: PR #2332 — fix: stage only existing pathspecs in strategy-tribunal commit

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2332
- **Head:** `5a440df`
- **Author:** eltonaguiar (owner). Reviewed 2026-12-14T23:28Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Change (1 file, .github/workflows/strategy-tribunal.yml, +9/-1)
`git add <3 pathspecs> … || true` masked a silent no-op: `git add` aborts the whole
call (exit 128) on ANY unmatched pathspec, and `audit_trail/data/emitter_audit.json`
only exists after an `--apply` run, so every weekly run staged nothing and printed
"No tribunal changes to commit" (issue #2328). Fix loops the pathspecs and does
`git add -- "$f"` only when `[ -e "$f" ]`.

## Checks (head 5a440df)
`QA Market Validation` SUCCESS (0 annotations); `deploy` SUCCESS (warnings only).

## Actionable items
None. Review-only documentation.
