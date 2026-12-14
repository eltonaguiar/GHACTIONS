# Review: PR #2263 — fix: streamer per-row error detail (stmt->error)

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2263
- **Head:** `d502ec0`
- **Author:** eltonaguiar (owner). Reviewed 2026-12-14T08:28Z.

## Verdict
~~APPROVE~~ **SUPERSEDED 2026-12-14 03:28 EST — REJECT.** This APPROVE read green CI
(`guard`, `lint`, php52 lint, conflict-marker, Gitleaks) and stopped there; green CI cannot see this
class. `?:` is PHP **5.3+**, and `favcreators/docs` deploys as `findtorontoevents.ca/fc` on 50webs
**PHP 5.2.17** — a parse error, so the endpoint stops emitting JSON entirely. Corrective review with
measurements: `2026-12-14-pr-2263-php52-shorthand-ternary-REJECT.md`.

## Change (1 file, favcreators/docs/api/update_streamer_last_seen.php, +2/-2)
`$conn->error` is empty for a mysqli *statement* execute() failure; the two error
branches now use `($stmt->error ?: $conn->error)` so the blank-error half of #2258
reports the real reason. Follow-up to #2262 (Zephyr-reviewed bind_param fix).

## Checks (head d502ec0)
All green/skipped: guard, lint, conflict-marker-scan x2, Gitleaks PR diff.

## Actionable items
- **Do not merge as written** — see the corrective review named above: replace `($stmt->error ?: $conn->error)`
  with a hoisted `$stmt->error` plus a full `!== '' ? ... : ...` ternary, and read it before `close()`.
