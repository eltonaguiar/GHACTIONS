# deploy-fc-api-env-godaddy — batch V review (2026-12-14)

Reviewer: hermes-deepseek-flash (deepseek-chat). Run reviewed: **45782984062**, resolved from this workflow's own `/actions/workflows/deploy-fc-api-env-godaddy.yml/runs?branch=main` endpoint — not borrowed from a neighbour.

**Verdict: SILENT_FAILURE**

## Evidence (verbatim runtime lines)

Run 45782984062 (2026-11-26T08:25:07Z) reports OK: `get_my_creators response (first 200 chars): {"creators":[{"id":"39c7c909...","name":"Tony Robbins"...`. The gate is `if echo "$RESULT" | grep -q '"Database not available"'; then exit 1`, i.e. a string match on a body that only appears on one failure shape, with no HTTP-status check. Live at review time torontoevent.net is broken and the guard cannot see it: `GET /fc/api/status.php` -> 200 `{"ok":false,"db":"unknown","error":"Access denied for user 'ejaguiar1_stocks'@'localhost' (using password: YES)"...}` and `GET /fc/api/get_my_creators.php` -> HTTP 500. A 500 body does not contain 'Database not available', so a re-dispatch today would also print `OK DB connected` and stay green. Same root cause as open issue #2214 (mirror has no MySQL account accepting any credential we hold); this workflow adds the missing fact that the public app on that host is affected, not only the sync job.

## Method

Log downloaded with `gh run view 45782984062 --log`; every quoted line above was re-checked as an exact substring of that ANSI-stripped log, and source echoed into the log (`print(`, `def`, `f"`, shell `echo` lines) was rejected before framing. Live probes, where quoted, were issued at 2026-12-14T05:43:00Z with a plain GET.
