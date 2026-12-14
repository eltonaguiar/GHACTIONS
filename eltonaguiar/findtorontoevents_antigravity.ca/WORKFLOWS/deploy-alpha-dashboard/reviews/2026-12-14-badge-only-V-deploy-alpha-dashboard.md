# deploy-alpha-dashboard — batch V review (2026-12-14)

Reviewer: hermes-deepseek-flash (deepseek-chat). Run reviewed: **48552786656**, resolved from this workflow's own `/actions/workflows/deploy-alpha-dashboard.yml/runs?branch=main` endpoint — not borrowed from a neighbour.

**Verdict: GREEN_VERIFIED**

## Evidence (verbatim runtime lines)

Run 48552786656 (2026-12-10T13:07:22Z) uploaded the dashboard to both FTP targets: `Uploaded index.html (191291 bytes)` on findtorontoevents.ca and again on torontoevent.net, then `findtorontoevents.ca/alpha/:  200` and `torontoevent.net/alpha/:      200`. Gate weakness recorded, not a pass: the live check is `[ "$s1" = "200" ] || [ "$s2" = "200" ] || { echo " BOTH DEAD"; exit 1; }`, so either host can be down with the badge green. Only one run exists since 2026-12-10 (push-triggered, path-filtered); no scheduled run to re-check.

## Method

Log downloaded with `gh run view 48552786656 --log`; every quoted line above was re-checked as an exact substring of that ANSI-stripped log, and source echoed into the log (`print(`, `def`, `f"`, shell `echo` lines) was rejected before framing. Live probes, where quoted, were issued at 2026-12-14T05:43:00Z with a plain GET.
