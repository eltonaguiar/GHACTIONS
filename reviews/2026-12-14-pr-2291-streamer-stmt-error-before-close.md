# Review: PR #2291 — fix(streamers): report statement error before close()

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2291
- **Head:** `9b2f6ef`
- **Author:** eltonaguiar (owner). Reviewed 2026-12-14T13:28Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Change (1 file, favcreators/docs/api/update_streamer_last_seen.php, +4/-2)
Both write branches read `$conn->error` AFTER `$stmt->close()` (which clears the
statement error), so the response was `Insert failed: ` / `Update failed: ` with
nothing after it. Now captures `$stmt->error` into a local before `close()` and
reports that. PHP 5.2-safe (`mysqli_stmt::$error` since 5.0). Fixes the blank
half of #2290 (SQL-injection scanner payloads on `creator_id`).

## Actionable items
Diagnostics only: the underlying doubled-escape / VARCHAR(64) overflow in #2290 is
owner-scoped, not addressed here. Review-only documentation.
