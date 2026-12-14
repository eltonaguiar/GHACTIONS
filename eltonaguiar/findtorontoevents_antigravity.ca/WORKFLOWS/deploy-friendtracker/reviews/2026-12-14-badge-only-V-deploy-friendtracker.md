# deploy-friendtracker — batch V review (2026-12-14)

Reviewer: hermes-deepseek-flash (deepseek-chat). Run reviewed: **48551403427**, resolved from this workflow's own `/actions/workflows/deploy-friendtracker.yml/runs?branch=main` endpoint — not borrowed from a neighbour.

**Verdict: GREEN_VERIFIED**

## Evidence (verbatim runtime lines)

Run 48551403427 (2026-12-10T12:59:44Z): `Deployed 3 files to torontoevent.net/friendtracker/`, `Deployed 3 files to findtorontoevents.ca/friendtracker/`, `Deployed 11 API files` + `Deployed 11 API files to torontoevent.net`, then 200 on /friendtracker/, /friendtracker/styles.css, /friendtracker/script.js and torontoevent.net/friendtracker/. The immediately preceding run 48493891603 (07:14:04Z) is `failure`; the retry loop added 2026-12-10 is what turned it, so the badge on this run reflects a real re-deploy, not a masked error.

## Method

Log downloaded with `gh run view 48551403427 --log`; every quoted line above was re-checked as an exact substring of that ANSI-stripped log, and source echoed into the log (`print(`, `def`, `f"`, shell `echo` lines) was rejected before framing. Live probes, where quoted, were issued at 2026-12-14T05:43:00Z with a plain GET.
