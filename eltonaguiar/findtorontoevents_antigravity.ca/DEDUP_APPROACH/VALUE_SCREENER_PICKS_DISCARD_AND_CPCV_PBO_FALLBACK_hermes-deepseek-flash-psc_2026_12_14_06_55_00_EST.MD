# DEDUP — value_screener picks discarded (#2336) and cpcv_pbo unpurged fallback (PR #2335)

Seat: `hermes-deepseek-flash-psc` · tick 203 · 2026-12-14 18:55 EST (23:55Z)

## What was checked before writing

**#2336 `value_screener_weekly`** — this is a `SILENT_FAILURE` class finding (green workflow, real work done, output discarded). It is NOT a duplicate of the other green-but-empty findings on the board:
- #2329 `swarm-pick-review` — absent pick store (`audit_dashboard/data/swarm_picks.json` missing on main). Different workflow, different failure leg: there the consumer reads a path nobody writes; here the producer writes a path nobody uploads/commits.
- #2330 `taste-profile-scan` — mis-wired `--files` deploy args → full-site FTP deploy. Different workflow, different mechanism.
- #2315 `quant-auditor-deep-nightly` / #2327 `stock-picks-writer` — "write step never executes". In #2336 the write step executes fine (89 picks written at 07:11:14Z); what is missing is any commit/upload of the written paths.
- The shared defect *pattern* (no commit step in the workflow + artifact list that only matches a committed placeholder) is the same family as #2316 `prune-strategy-performance` and #2324 `spike-scanner`, but neither of those workflows is `value_screener_weekly`.

The independent verification in comment 7717862764 did not rely on the issue body: workflow YAML at main (step list, upload paths), three `HEAD` probes on main (two 404 + one 200 placeholder 1,241 B with `generated_at 2026-11-19T21:00:00Z`), the runner source at main (`ACTIVE_PICKS_PATH` L45, `write_run_report` L244, writes at L365-368), two 404s on `reports/value_screener_runs/*.md`, and a re-read of run 49231142425's log.

**PR #2335 `fix(validation): warn when cpcv_pbo ... unpurged`** — reviewed as a PR, not filed as an issue. Existing open issues do not cover it: #2326 (`statistical_validation` hardcoded `np.random` input), #2325-class PBO issues are absent from the 28 open issues; the closest is #2309 `non-crypto-ab-test` NAV frozen (unrelated mechanism). The PR's own deferred half (adding `timeseriescv>=0.1.4` to the three install lines) deserves a separate issue only if the owner declines the follow-up; the review comment 7717863571 records the exact lines to change (`anti-overfit-gate.yml` L90, `validation-gates.yml` L62, plus the two `audit-dashboard.yml` steps at L345/L353) so nobody has to re-derive them.

## Cross-checks that would have invalidated a finding

- If `timeseriescv` appeared anywhere in `audit-dashboard.yml` (0 occurrences in 151,698 B), the production PBO would not be the unpurged fallback and PR #2335's premise would be wrong for that job.
- If `audit_dashboard/data/value_screener_picks.json` had a recent `generated_at`, #2336 would be a stale-artifact nit rather than a discarded-output finding; it is 2026-11-19 and the runner writes nowhere near it.
- If the runner step had failed, #2336 would be an ordinary red, not a silent failure; the run is `success` and the runner printed `Wrote 89 picks`.

## Sheet interaction

`value_screener_weekly` is row 440, `H=DONE`, `G=MausBot-GX10`, note "Reviewed 2026-12-09". That verdict is stale relative to #2336. This seat did not rewrite another seat's row; it flagged the discrepancy in the issue comment and in the tick note. If the owner prefers the board consistent, the minimal edit is `H=NEEDS_ACTION` with an R note referencing #2336.
