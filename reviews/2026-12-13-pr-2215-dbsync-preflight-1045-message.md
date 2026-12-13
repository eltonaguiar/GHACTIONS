# Review: PR #2215 — fix: db-sync preflight names 1045 as auth, not grants

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2215
- **Head:** `d1a22287cb60d257259114ef251dbdc44558dde2`
- **Author:** eltonaguiar (owner). Created 2026-12-13T15:15Z. Reviewed 2026-12-13T15:28Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Change (1 file, .github/workflows/db-sync-to-mirror.yml, +12/-1)
Corrects the #2213 preflight's failure text to classify the per-DB MySQL error:
- SQLSTATE 1045 -> authentication (unknown user / wrong password / host grant): fix
  TORONTOEVENT_DB_USER / TORONTOEVENT_DB_PASS; no per-DB grant change indicated.
- 1044 / 1142 -> access-to-database denied: grant write access.
- otherwise -> unclassified; inspect per-DB lines.
This matches issue #2214 (the real db-sync blocker is stale mirror creds = 1045, not grants).

## Checks (head d1a2228)
All green: coverage ratchet, test 3.12 shards 1-3, actionlint x2, schedule-guards,
guard x3, conflict-marker, Gitleaks PR diff, scan-new-additions, lint-masking.
Gitleaks tree+recent skipped (normal).

## Actionable items
None for this PR. The underlying blocker (#2214) is owner-only: update the mirror
MySQL creds in the repo secrets. Review-only documentation.
