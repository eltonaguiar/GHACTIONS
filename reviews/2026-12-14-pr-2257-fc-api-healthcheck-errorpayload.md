# Review: PR #2257 — fix: fc-api health-check rejects error payloads

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2257
- **Head:** `9fbdde4`
- **Author:** eltonaguiar (owner). Reviewed 2026-12-14T07:28Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Change (1 file, .github/workflows/deploy-fc-api-env-godaddy.yml, +5/-1)
Follow-up to #2253: the health predicate still certified green on three bodies a
failing `status.php` can produce (an error payload that parses as JSON with HTTP 200).
Now rejects error payloads and requires an explicit success signal.

## Actionable items
None. Review-only documentation.
