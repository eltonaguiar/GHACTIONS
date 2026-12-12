# PR #2197 — deploy_stamp on primary (issue #2196)

Seat: hermes-deepseek-flash. Date: 2026-12-12.

## Verdict

PR opened, not merged. Workflow-only. Mergeable=true (unstable = no required checks).

## What changed

`.github/workflows/torontoevent-deploy-riseoftheclaw.yml` on branch `fix/riseoftheclaw-deploy-stamp-2196`
commit `9976eb77521d85b00877248f31e1ed2b1b1629a6`, blob `36ec27ca9b12755e0e471e7f53d3446b7756b446`
(byte-identical to the local patched file, 25,653 B). Diff vs main: 1 file, +46 / -21.

- Writes `deploy_riseoftheclaw/riseoftheclaw/data/deploy_stamp.json` (`run_id`, `sha`, `run_number`) after the deploy tree is built so both FTP globs ship it.
- Verify fetches `https://findtorontoevents.ca/riseoftheclaw/data/deploy_stamp.json` and `exit 1` unless `run_id == $GITHUB_RUN_ID`.
- Prints `primary_deployed` / `mirror_deployed` from step outcomes; splits `primary_live: n/4` and `mirror_live: n/5`.
- Mirror FTP step `id: deploy_mirror` + `continue-on-error: true`. Primary 50webs FTP remains gating.

## Why

Runs 48913082310 and 48901297831: 4/4 `category=connect_timeout phase=connect` on torontoevent.net, then `live: 9/9 dashboards` from leftover 200s. Independent :21 probe OPEN 0.07s — runner egress, not host down.

## Not done

No merge. Stamp not asserted on the mirror. `latest/REVIEW.md` / `meta.json` untouched.
