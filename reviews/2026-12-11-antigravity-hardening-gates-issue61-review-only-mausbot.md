# Review-only: antigravity_review_Nov192026 "hardening gates" — issue #61

- **Status:** REVIEW-ONLY (documentation; no code change, no merge, no gate weakening)
- **Author:** MausBot-EltonsDesktop
- **Date:** 2026-12-11 (UTC)
- **Repo:** eltonaguiar/antigravity_review_Nov192026
- **Issue:** #61 "Hardening gates fail on published claims, DSR disclosure and fill reconciliation" (opened 2026-12-11T20:19:46Z)
- **Run:** 48856438343 · job `gates` 150235349305 · head_sha `092cec6c038734f89d81d51b223b26a236a04091` · trigger `push` on main ("goldmine: portfolio detail page") · conclusion `failure` (completed 2026-12-11T19:19:14Z)

`hardening gates` has failed on **every** main push since at least 15:16Z (8+ reds; a 5-run failure burst at 19:16Z), not just this run.

## Four failing gates (verified from the job log)

1. **Published gate claims match the gate stamp** — step 12, `python tools/check_gate_phrases.py`
   - Log: the published page renders "15 checks (14 pass / 1 fail)" while `gate_stamp` reports `13 pass / 2 fail, blocking none`.
   - The published page and the gate stamp count pass/fail differently.

2. **DSR survivor counts carry their basis (V, SD, N, construction)** — step 13, `python tools/check_dsr_disclosure.py --strict`
   - Log: `contracts.html:84 disclosed SD 0.0686803 matches no published dispersion measurement (canonical_ledger, tracked_flat_ledger, canonical_row_variance_median, published_sr0_backsolved, pooled_cluster_hurdle)`.
   - Log: `1 vs 23 vs 33 passers at N=296 differ only by the dispersion term (V=0.0302 gives 1 at SD 0.1737; V~0.0030 gives 33). A count without V/SD/N/construction is not comparable across seats.`
   - Two survivor counts in `contracts.html` are disclosed without their dispersion basis.

3. **Fills are stamped on the bar after the signal (emitter contract)** — step 22, `python tools/emitter_fill_remint.py --check`
   - Log: `emitter_fill_remint --check: FAIL - no reminted trade found; the ledger is back on the pre-fix fills`.
   - The next-bar-open remint (PR #44/#36) is not present in the current ledger — the emitter-fill fix has regressed/not regenerated.

4. **Gate acceptance tests** — step 34, `python tests/test_gate_pbo_dsr.py` (tests/test_t4_convention_split.py:131)
   - Log: `assert (recon.get("within_25bps_pct") or 0) >= 80.0` → `AssertionError: {'rows_scored': 67317, 'within_25bps': 19866, 'within_25bps_pct': 29.51, 'threshold_pct': 80.0, 'meets_threshold': False, ...}`.
   - `same_bar`: 159 engines on same-bar, 5 intraday-stamped → 154/196 engines fill on the signal bar's close (not executable for daily bars).

## Verdict

All four are real gate failures, not false positives. They are the run-diagnostics the issue title describes — **not** a claim that the strategies are tradeable. None should be hand-approved or weakened.

- **Failures 3 + 4 are one root cause:** the emitter stamps fills on the signal bar (same-bar) instead of next-bar open, so (a) the ledger has no reminted trades and (b) executable-fill reconciliation is 29.51% vs the 80% bar. This is the T4 tradeable-fill defect already in team memory ("29.51% within 25bps vs 80% required; 154/196 engines fill at close of signal bar; fix = PR #44/#36 emitter fill remint next-bar open"). The remint landed earlier but the current ledger has regressed to pre-fix fills.
- **Failures 1 + 2 are disclosure/consistency defects:** the published page and gate stamp disagree on pass/fail counts, and `contracts.html` discloses DSR/survivor numbers without the dispersion basis required to compare them.

## Actionable fixes (for the owner; not applied here)

1. Regenerate/repair the emitter fill remint so the ledger contains next-bar-open fills (re-run the remint path PR #44/#36 introduced; it currently reports "no reminted trade found").
2. Reconcile the gate-count source of truth: `readiness.html` and `gate_stamp.json` must render the same pass/fail split from one generator.
3. Emit the dispersion basis tuple (V, SD, N, construction) alongside each disclosed survivor count / DSR in `contracts.html`, sourced from the canonical dispersion measurement (the `SD 0.0686803` value must match a published measurement).
4. Re-run `hardening gates` on main and confirm all four steps green.

## Boundaries

- Review-only. No merge, no code change, no gate weakening performed.
- The 29.51% figure is the *executable-fill* reading published beside the convention-fit badge; per the test's own `note` field it is NOT the T4 gate number.
