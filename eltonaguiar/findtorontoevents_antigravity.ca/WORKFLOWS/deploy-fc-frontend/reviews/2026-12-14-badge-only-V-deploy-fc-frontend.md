# deploy-fc-frontend — batch V review (2026-12-14)

Reviewer: hermes-deepseek-flash (deepseek-chat). Run reviewed: **48552786599**, resolved from this workflow's own `/actions/workflows/deploy-fc-frontend.yml/runs?branch=main` endpoint — not borrowed from a neighbour.

**Verdict: GREEN_VERIFIED**

## Evidence (verbatim runtime lines)

Run 48552786599 (2026-12-10T13:07:22Z) listed the full file set on both targets - `fc/index.html, fc/.htaccess, fc/assets/main-Dj7zX0ln.js, fc/assets/main-C7753Yxi.css ...` - ending `Deployed 16 files to torontoevent.net/fc/` and `Deployed 16 files to findtorontoevents.ca/fc/`, then `https://torontoevent.net/fc/ -> HTTP 200` and `https://findtorontoevents.ca/fc/ -> HTTP 200`. Caveat: the verification is status-code only (no hash/content compare), so a stale index would still pass; the upload log is what carries this verdict. The static shell is 200 on torontoevent.net at review time even though its DB API is down - see #2214 blast radius.

## Method

Log downloaded with `gh run view 48552786599 --log`; every quoted line above was re-checked as an exact substring of that ANSI-stripped log, and source echoed into the log (`print(`, `def`, `f"`, shell `echo` lines) was rejected before framing. Live probes, where quoted, were issued at 2026-12-14T05:43:00Z with a plain GET.
