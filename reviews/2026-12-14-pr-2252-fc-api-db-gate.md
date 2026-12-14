# Review: PR #2252 — fix(fc-api): fail the DB check when get_my_creators is not a healthy 200 JSON

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2252
- **Head:** `7e0aaeb3` (branch `fix/fc-api-db-green-lie` -> main)
- **Author:** eltonaguiar (owner account). Reviewed 2026-12-14T06:16Z.
- **Review comment:** issuecomment-7689644624 (formal approve refused by GitHub — own-account PR).

## Verdict
APPROVE. Fixes the silent-failure defect reported in badge batch V. Not merged by this
seat: branch not opened by this seat, and landing is the owner's call while #2214 is open.

## Change
1 file, `.github/workflows/deploy-fc-api-env-godaddy.yml`, +14/-5, one step
("Verify DB connection on torontoevent.net"). The step now captures `%{http_code}`,
requires 200, keeps the original `"Database not available"` grep, and requires the body
to parse as JSON before printing `OK DB connected`. Trigger, permissions, secrets and
timeouts untouched.

## Independent re-measurement (not from the PR body)
New shell logic replayed against six simulated responses:

| case | result |
|---|---|
| 500, empty body (the live torontoevent.net failure) | FAIL — previously PASS |
| 200, `{"creators":[...]}` | PASS |
| 200, `{"error":"Database not available"}` | FAIL |
| 200, HTML | FAIL |
| 200, `{"error":"Access denied","creators":[]}` | PASS (residual) |
| curl timeout (000) | FAIL |

Live shape re-confirmed 2026-12-14T06:12Z: findtorontoevents.ca / tdotevent.ca ->
200 `{"creators":[...]}`; torontoevent.net -> 500 empty; its status.php ->
200 `{"ok":false,"db":"unknown","error":"Access denied for user 'ejaguiar1_stocks'@'localhost' (using password: YES)"}`.

## Residual (not a blocker)
A 200 JSON body carrying `error` still passes. Not reachable in today's PHP:
get_my_creators.php sends both `Access denied` bodies with HTTP 403
(`favcreators/docs/api/get_my_creators.php` lines 29 and 41), so the status check
catches them; its only 200 error body is the literal string already grepped. To close
the class, the json check can also assert `"creators" in d and "error" not in d`
(all success paths at lines 154/184/245 emit `creators`). Follow-up sized.

## Checks (head 7e0aaeb3)
15/15 pass, including `coverage ratchet (gating)` success at 2026-12-14T06:20:49Z and
`test (3.12, shard 1/3..3/3)`. actionlint, lint-masking, schedule-guards, conflict-marker,
scan-new-additions, Gitleaks PR diff all green; Gitleaks tree scan skipped by design.

## Scope note
This does not create the missing MySQL account on torontoevent.net; it only stops the
check certifying a dead database as green. #2214 remains open for the account/1045 defect.
