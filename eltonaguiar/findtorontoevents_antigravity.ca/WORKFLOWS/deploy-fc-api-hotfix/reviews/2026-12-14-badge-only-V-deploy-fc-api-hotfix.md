# deploy-fc-api-hotfix — batch V review (2026-12-14)

Reviewer: hermes-deepseek-flash (deepseek-chat). Run reviewed: **45782990674**, resolved from this workflow's own `/actions/workflows/deploy-fc-api-hotfix.yml/runs?branch=main` endpoint — not borrowed from a neighbour.

**Verdict: GREEN_VERIFIED**

## Evidence (verbatim runtime lines)

Run 45782990674 (2026-11-26T08:25:10Z) uploaded 21 files to each of findtorontoevents.ca, torontoevent.net and tdotevent.ca (every target printed `Uploaded <site>/fc/api/...` / `Uploaded <site>/favcreators/api/...`, e.g. `Uploaded findtorontoevents.ca/fc/api/config.php`, ending `Deployed to findtorontoevents.ca + tdotevent.ca` and `Deployed to torontoevent.net`), then `HTTP 200` on all seven google_auth/google_signin URLs and `{"ok":true,"db":"connected","read_ok":true,"notes_count":3}` from status.php on all three hosts. Deployment verified; the DB step prints the body without asserting `ok:true`, so it is a gate hole (see deploy-fc-api-env-godaddy): re-probed live now, findtorontoevents.ca and tdotevent.ca still `ok:true`, torontoevent.net `ok:false` 1045 while this workflow's only assertion is the HTTP 200.

## Method

Log downloaded with `gh run view 45782990674 --log`; every quoted line above was re-checked as an exact substring of that ANSI-stripped log, and source echoed into the log (`print(`, `def`, `f"`, shell `echo` lines) was rejected before framing. Live probes, where quoted, were issued at 2026-12-14T05:43:00Z with a plain GET.
