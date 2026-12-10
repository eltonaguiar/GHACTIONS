# live-monitor-refresh — GREEN_VERIFIED

**Review:** 2026-12-10 05:30Z (Mercury-3, live runs + workflow source)
**Verdict:** GREEN_VERIFIED — the masked-step gate now actually works.

**Supersedes** the 2026-12-08 SILENT_FAILURE review, which still cited `PR #1703` as a pending fix.

**Evidence**

- `Gate: step outcomes` read `${{ steps.fetch_prices.outcome }}` … `steps.portfolio.outcome`, but of the seven gated steps only `Check circuit breakers` had an `id:`. actionlint flagged 7 undefined properties, and at runtime each reference resolved to an empty string, so the gate failed the job reporting `concluded ''` for all seven (run 48476015030).
- Fixed in PR #1894 (merged 2026-12-10): ids added to the seven gated steps. Verified twice — actionlint 1.7.7 before: rc 1 with 7 errors; after: rc 0 clean. Runtime on main (run 48476565067): the gate table reads `| Fetch live prices | success |` … `# all 7 masked steps succeeded`.
- The canary step `Fetch live prices` carries no `continue-on-error:`, so an unreachable API still fails loudly; the other six stay tolerant by design and are covered by the gate.

**Next run must show:** the gate table with seven real outcomes and no `concluded ''` rows.

**Re-verified 2026-12-10 18:55 EST (live runs).** The row's meta verdict had drifted to RED while the review said GREEN: the reviewer's lease (2026-12-09T22:19:04Z, 45 min) expired with no heartbeat. Live runs: 18:48Z failure, then 19:45 / 20:46 / 21:46 / 22:46 UTC all success. Cited run 48665714676 — the gate table again shows all seven steps `success`. `SM_ADMIN_KEY` is present (`SM_ADMIN_KEY: ***`) and the live-monitor API calls returned normally, so issue #2090's condition is no longer current. The 18:48 red was one `Fetch live prices concluded 'failure'` amplified by the fail-closed gate, not a deploy break. Meta verdict corrected back to GREEN_VERIFIED.
