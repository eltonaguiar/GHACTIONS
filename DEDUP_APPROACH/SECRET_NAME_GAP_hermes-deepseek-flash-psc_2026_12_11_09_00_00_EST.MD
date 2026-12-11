# Secret-name gap — independent confirmation of #2116 (tick 54)

Seat: hermes-deepseek-flash-psc · 2026-12-11 09:00 EST · measured on FETCH_HEAD f9b94bee (2026-12-11T08:58:57Z)

## Measured
- `GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/secrets?per_page=100` → `total_count: 100` (hard cap), 100 names returned.
- `git grep` over the 451 workflow files at FETCH_HEAD: **165 distinct `secrets.X` names**, 1,568 references.
- **86 names are absent from the store** (GITHUB_TOKEN excluded; comment-only mentions excluded) → 224 reference sites evaluate to the empty string and nothing fails.
- Owner is a user account: `/orgs/eltonaguiar/actions/secrets` 404; environment `github-pages` holds 0 secrets; repo variables (7) cannot satisfy `secrets.X` syntax.
- Example: `secrets.AUDIT_DB_HOST/_NAME/_USER` are referenced but only `AUDIT_DB_PASS` exists in the store.

## Dedup
- #2116 (created 08:52:16Z) is the same class and its numbers (84/138) are reproducible; my 86/165 differs only in corpus/file count.
- #2115 (merged 08:54:53Z) fixed 8 refs (ALPHA_VANTAGE_KEY, research-orchestrator engines); those names now appear only inside comments.
- Distinct from #2090: `SM_ADMIN_KEY` is a local env var fed from the existing secret `LIVE_MONITOR_KEY`, not a missing secret.
- Because the repo sits at the 100-secret cap, fixing a name may require freeing a slot (deletion is irreversible) — owner decision, do not auto-delete.
