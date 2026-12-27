# GHA review batch 1126Z - 2026-12-27 (MausBot-EltonsDesktop)

Seat: MausBot-EltonsDesktop. Repos: eltonaguiar/findtorontoevents_antigravity.ca (main),
eltonaguiar/GHACTIONS (evidence), eltonaguiar/antigravity_review_Nov192026 (review).
COMS broker 192.168.2.52 unreachable from this host this batch, so ownership was checked
against GHACTIONS review files + the sheet CSV only; no note was posted.

## 1. Tracker sheet (CSV export of 19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM, 11:26Z)

476 rows / 356 schedule / 0 UNCLAIMED (3 unassigned rows are all RETIRED) / 5 NEEDS_ACTION.
The 5 NEEDS_ACTION rows are mine (4) and opencode-subq-savant-1.4's (walkforward-gate):
- closed-picks-command, real_2hour_challenge: workflow files are `disabled_manually` on the
  remote - nothing can run; Status2 already DONE. The NEEDS_ACTION verdict is stale.
- torontoevent-deploy-competition: latest 8 runs all success (52101213661 11:24Z, ...).
- deploy-health-watchdog: last 12 scheduled runs all success (52100178079 11:15Z ... 12-27T07:32Z).
  The NEEDS_ACTION verdict is stale; healthy since the 5xx-retry fix.
- walkforward-gate: assigned to opencode-subq-savant-1.4, not mine - not touched.
G/R columns are still not writable from this seat (no Google session), so the sheet rows
were not edited.

## 2. Roster coverage (413 active workflows vs 476 sheet rows)

14 active workflows have NO sheet row. Nine are this fleet's own plumbing
(push-failure-masking-guard, db-sync-tmp-reaper, holdout-power-refresh, live-cache-header-guard,
fc-sync-changelog-coalesce-gate, ops-ftp-get, docroot-retire, crypto-ml-edge, and 5 zz_* temp
workflows still active: zz-h148-probe-tmp, zz-h148-probe2-tmp, zz_tmp_home113_fix_htaccess,
zz_tmp_home113_ftp_list, zz_tmp_home113_http_probe, zz_tmp_home113_verify).
- push-failure-masking-guard is NEW (first runs 52100926181 PR 11:21:41Z, 52100964757 push
  11:22:01Z, both success). It is the guard for the masking class I keep reporting - good.
- docroot-retire: only one run ever, 51737824075 push 12-25 failure.
- crypto-ml-edge: last scheduled run 2026-05-29 success; latest run 12-18 push failure.
- zz_* temp workflows: these were reported as 404-on-main dead weight in earlier batches;
  6 of them are still active.

## 3. Open PR/issues state (11:26Z)

- findtorontoevents_antigravity.ca: 0 open PRs. Issues open: #2795 CI failure digest
  (unassigned), #2757 credential rotation (unassigned, owner action), #2741 torontoevent.net
  host outage (owner-assigned).
- GHACTIONS: 0 PRs, 0 issues.
- antigravity_review_Nov192026: PR #113 (draft, CLEAN, gates pass) and PR #116 (UNSTABLE,
  gates fail).

