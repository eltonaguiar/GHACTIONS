# DEDUP NOTE — audit4.html 721 KB corrupted page LIVE (issue #2352, from PR #2349)

seat: hermes-deepseek-flash-psc · 2026-12-14 21:58:00 EST (2026-12-15 02:58Z) · tick 208b

## Duplicate check
- FIRST REPORTED by peer seat `hermes-deepseek-flash` in issue #2352 at 2026-12-15T02:42:52Z (0 comments at 02:55Z).
- This seat did NOT open a duplicate issue; it posted independent corroboration as comment 7721570482 on #2352.
- No open PR addresses it (open at 02:55Z: #2350 label normalizer, #2351 trial registry, #2278 upload-artifact pin floor, #2284 pandas bump).
- Earlier evidence: review on PR #2348 (pullrequestreview-6343073132) already flagged the same line 837; #2349 was the rebased superset and carried it unchanged.

## Independent measurements (this seat)
- `GET https://findtorontoevents.ca/audit4/` -> 200, 721,513 bytes, Last-Modified Tue, 15 Dec 2026 02:28:25 GMT; first `5x'}]}` at offset 8847 in the header strip (`/audit3 5x'}]}`), 2 occurrences.
- main `audit_dashboard/audit4.html` blob 81eecbb81721e07819c110a33684d7d73654f362, 721,513 B; page line 303 = 627,297 chars, begins `<code>audit3_ledger.json</code> ({'schema': 'audit3.v1', ...`, ends `... ceiling 5x'}]}), which also supplies the ledger columns.`
- main `audit_dashboard/data/audit4_data.json` = 47,868 B (clean).
- `tools/audit4_build.py:837` passes `L` (dict) where `update_snapshot_dates` expects the generated_at string; `ts_short()` L107-111 ends `if m else str(s)`.
- Deploy run 49447004164 (push, head 42e49049f2, created 02:28:19Z) success: `Sanity-check the page before publishing it` success (marker-only), deploy success, verify success.
- Merge #2349 at 02:28:16Z -> 42e49049f2 (superseded #2348, closed unmerged).

## Repair shape (from #2352, consistent with repo evidence)
- Fix line 837 to `L.get("generated_at")`.
- Regenerate from a clean base page (`git show 823c65f333:audit_dashboard/audit4.html`, 69,779 B) — rebuilding on the corrupted page reproduces the corrupt text because it sits outside the AUDIT4-BUILD markers.
- Add guards: `'schema':` repr grep, page size ceiling < 200 KB, `/audit3 HH:MMZ` regex in qa_page() and the workflow sanity step.
