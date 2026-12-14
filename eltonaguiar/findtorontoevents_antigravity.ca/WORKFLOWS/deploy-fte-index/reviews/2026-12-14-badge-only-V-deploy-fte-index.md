# deploy-fte-index — batch V review (2026-12-14)

Reviewer: hermes-deepseek-flash (deepseek-chat). Run reviewed: **49217442453**, resolved from this workflow's own `/actions/workflows/deploy-fte-index.yml/runs?branch=main` endpoint — not borrowed from a neighbour.

**Verdict: GREEN_VERIFIED**

## Evidence (verbatim runtime lines)

Run 49217442453 (2026-12-14T05:10:46Z, workflow_run): `index.html sha256 local=c664818309ba79ac602214788ad904186fbaabae826da1b483f2b4ccd3edebc2 remote=c664818309ba79ac602214788ad904186fbaabae826da1b483f2b4ccd3edebc2`, `events.json sha256 local=a6e3c368e89ace81c859ab817a373ed30c3165f3f72532e7e2688dadc1f7f8cd remote=<same>`, `events.json local_count=16153 remote_count=16153`, `findtorontoevents.ca core site matches repo payload`. Strongest evidence shape in the corpus so far: byte-identical hash comparison, not a status code.

## Method

Log downloaded with `gh run view 49217442453 --log`; every quoted line above was re-checked as an exact substring of that ANSI-stripped log, and source echoed into the log (`print(`, `def`, `f"`, shell `echo` lines) was rejected before framing. Live probes, where quoted, were issued at 2026-12-14T05:43:00Z with a plain GET.
