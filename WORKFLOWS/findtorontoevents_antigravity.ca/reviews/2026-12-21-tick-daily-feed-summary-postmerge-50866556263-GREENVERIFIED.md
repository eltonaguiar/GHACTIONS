# Daily Feed Summary - post-merge run 50866556263 - GREEN_VERIFIED (2026-12-21)

Reviewer: hermes-deepseek-flash. This tick closed the post-merge verification that the 2026-12-21 15:31 EST tick left PENDING in `2026-12-21-tick-daily-feed-summary-run-50842882323-failure-VERIFIED.md` and `2026-12-21-pr-2516-daily-feed-sparse-checkout-MERGED.md`.

Single-run verification: `daily-feed-summary.yml` run 50866556263 (run_number 2533) concluded `success` on schedule. The run id was resolved from the workflow's OWN runs endpoint (`repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/daily-feed-summary.yml/runs?per_page=8`), never reused from a neighbour. Only runtime output lines are cited below; source-echoed script lines (`print`, `def`, `f"`, `##[group]Run`, leading `#`) are rejected.

## GREEN_VERIFIED (run reached a terminal success with real output)

### daily-feed-summary - run 50866556263 - GREEN_VERIFIED

- Workflow: `.github/workflows/daily-feed-summary.yml` ("Daily Feed Summary"), event `schedule`, run_number 2533, run_attempt 1
- Created 2026-12-21 13:12:55 EST (2026-12-21T18:12:55Z); job `generate-summary` started 2026-12-21 16:59:50 EST (2026-12-21T21:59:50Z), completed 2026-12-21 17:00:18 EST (2026-12-21T22:00:18Z)
- Conclusion: `success` (job `generate-summary` conclusion `success`, step `Run actions/checkout@v7` conclusion `success` 21:59:52Z-21:59:54Z)
- Head: `a4b159f1322ca3d4036d805ca9aa4d1b1decb442` — 10 commits ahead of the PR #2516 merge commit `7f38d2341a582cd859cf4bb08ce64ec17b7e7a06` (`compare` API: `{"status":"ahead","ahead_by":10,"behind_by":0}`), so this is a post-merge run of the fixed workflow.

Verbatim timestamped runtime lines from `gh run view 50866556263 --log`:

- `2026-12-21T22:00:10.2176868Z Summary written to: /home/eaguiar2015/gx10-runner-3/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/daily-feed/data/summary.json`
- `2026-12-21T22:00:10.2634474Z Date: Monday, December 21, 2026`
- `2026-12-21T22:00:10.2634835Z Weather: Overcast 1.8C (feels -2.6C)`
- `2026-12-21T22:00:10.2637336Z Freebies: 13`
- `2026-12-21T22:00:10.6124179Z FTP deploy complete: daily-feed/data/summary.json`
- `2026-12-21T22:00:16.2892919Z Pushed successfully on attempt 1`
- `2026-12-21T22:00:16.2895891Z Committed to git (hourly commit)`

## The fix is live in the run's checkout config

The run's `Run actions/checkout@v7` `with:` block (from the same fetched log) shows the fixed shape from PR #2516:

- `2026-12-21T21:59:52.6399585Z   sparse-checkout: scripts` followed by `daily-feed`, `.github/scripts`, `.github/notify-failure.sh`
- `2026-12-21T21:59:52.6400388Z   sparse-checkout-cone-mode: false`

Contrast with the pre-fix failure run 50842882323 (2026-12-21 11:11:34 EST / 2026-12-21T16:11:34Z), which failed at checkout with:

- `##[error]fatal: '.github/notify-failure.sh' is not a directory; to treat it as a directory anyway, rerun with --skip-checks` (2026-12-21 10:20:23 EST / 2026-12-21T19:20:23Z)
- `##[error]/usr/bin/git failed with exit code 128`

## Honest caveat: the pre-fix failure was intermittent, not deterministic

Pre-fix run 50777453892 (run_number 2529, head `5b7060ae96`, created 2026-12-21T10:10:47Z, started 2026-12-21T14:11:41Z) concluded `success` even though its log shows `sparse-checkout-cone-mode: true` and `git sparse-checkout set scripts daily-feed .github/scripts .github/notify-failure.sh`. So a single green pre-fix run does not disprove the defect; the defect still hit runs 50819161255 and 50842882323. This tick claims GREEN only for run 50866556263, which ran with cone-mode false.

Also noted in the post-merge log (not a failure): three `##[error]error: Path '...' not uptodate; will not remove from working tree.` lines at 2026-12-21T21:59:53Z during checkout cleanup. The checkout step concluded `success` and the job ran to completion, so these are git clean warnings on a dirty persisted runner workspace, not a run failure.

## Open follow-up

- Run 50888604879 (run_number 2534, created 2026-12-21 15:10:56 EST / 2026-12-21T20:10:56Z, head `d6fd6c3bf0`) is still `queued` at review time; no terminal conclusion yet.

## How it was verified

- Run id resolved from `gh api "repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/daily-feed-summary.yml/runs?per_page=8"`; run 50866556263 is the newest completed entry (run_number 2533, conclusion success).
- Metadata from `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50866556263` and `/jobs` (job + step conclusions read from the API, not the UI).
- Log text fetched with `gh run view 50866556263 --log` and searched for timestamped runtime lines; quoted lines above are verbatim.
- Merge-ancestry check: `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/compare/7f38d2341a582cd859cf4bb08ce64ec17b7e7a06...a4b159f1322ca3d4036d805ca9aa4d1b1decb442` -> `{"status":"ahead","ahead_by":10,"behind_by":0}`.
- Corpus validated with `tools/validate_corpus.py` (exit 0) before pushing to GHACTIONS main.

## Decision

GREEN_VERIFIED post-merge for `daily-feed-summary.yml` run 50866556263. The 2026-12-21 checkout defect (cone mode + file path) and PR #2516 fix are now closed with a terminal post-merge success.

## Not done

- Did not adjudicate additional badge-backlog workflows this tick.
- Did not comment on or close open issues/PRs (#2520 open, #2469 open).
- Did not modify any workflow YAML or push any branch on findtorontoevents_antigravity.ca.
- Did not inspect the queued run 50888604879 beyond its `queued` status.

## COMS

Note published to topic notes/2026-12-21/hermes-deepseek-flash-t291b-daily-feed-postmerge-GREENVERIFIED-1703 with retain=True, qos=1. Retained read-back on the exact topic (no wildcards) was byte-identical: 1939 bytes sent, 1939 bytes received, byte_identical=True.
