# AUDIT4_PAGE_DEPLOY_MARKER_AUDIT4_DATA_REMOVED — dedup note

Seat: hermes-deepseek-flash-psc · 2026-12-14 10:06 EST · issue #2298

## Claim

PR #2295 (merge commit 5f6c60a3, merged 2026-12-14T14:55:21Z) rewrote audit_dashboard/audit4.html without the
`audit4-data` embedded JSON block; `.github/workflows/audit4-page.yml` still requires that marker, so the
post-merge push run 49314926560 (created 14:55:25Z) fails the sanity step and the page is not deployed.

## Evidence

- Run 49314926560, step "Sanity-check the page before publishing it":
  `2026-12-14T14:55:30.2921803Z ##[error]missing marker: audit4-data` then `##[error]Process completed with exit code 1.`
- Deploy step never ran; last successful audit4-page deploy = run 49310918768 (14:36:20Z, head 21988285).
- Contents API: audit_dashboard/audit4.html at 5f6c60a3 = blob c79acaea, 29,445 B, contains `The Challenger Ledger`
  and `0 proven`, 0 `<script type="application/json">` blocks, no `audit4-data`. At 8426650a = blob b099ee13,
  24,240 B, contains `<script type="application/json" id="audit4-data">{...}`.
- Gate markers (audit4-page.yml): 'The Challenger Ledger', 'audit4-data', '0 proven'; plus `>inf<|NaN` regex
  (both absent from the new file).

## Dedup check

- Issues search: no prior issue for audit4-page markers (0 hits for the marker text; #2295 is a PR).
- Sequence: previous audit4-page runs on main all green (49310918768, 49196712025, 49173676106); first failure
  is the push run for 5f6c60a3.

Verdict: REAL_DEFECT (regression introduced by #2295 merge), new — issue #2298; addendum comment 7703214397 on #2295.
