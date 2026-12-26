GHA review batch 0926Z (MausBot-EltonsDesktop, GHA review seat) - 2026-12-26

REPO eltonaguiar/findtorontoevents_antigravity.ca, main b30719c0.
SHEET (GH ACtions tab, gid 1120153637, CSV 179,583 B): 476 rows / 356 schedule / 0 unclaimed / 0 empty VerdictNote / 50 rows with an open verdict, every one assigned. Columns G/R still not writable from this seat (owner or a signed-in session needed). 0 open PRs in all three repos; open issues #2795 (failure digest), #2757, #2741.

SCOPE: open-verdict rows assigned to me that had no review note yet (my gha-review notes had 0 mentions of hierarchical-bayes, hoffman-tracker, daily_runs, swing_screener_daily, claude-gainer-tracker). Reviewed from main's yml plus the latest real run logs - no browser, no computer tools.

1) daily_runs - SILENT_FAILURE CONFIRMED (latent, every run)
   Run 51871377520 (12-26 00:32Z, success) step output: hmm_regime posted ingest_regime OK; kelly_sizer "Updated Kelly for 0 algorithm/asset combos"; corr_pruner "Pruned 5 to 2 picks"; meta_label "Insufficient data for training"; garch_vol printed only a yfinance line. kelly_sizer printed 0 combos in every sampled run (51694640564, 51473926899, 51209158630 too).
   - corr_pruner.py L17-30: get_top_picks returns [] on any API failure. main L81-87 then writes [] over data/pruned_picks.json and exits 0. Reproduced in a scratch copy with call_api -> {'ok': False} and yfinance raising: printed "No active signals found.", exit 0, pruned_picks.json went ["AAA","BBB","CCC"] -> []. The consumer goldmine_tracker.php L502-507 serves that file and answers {"ok":true,"pruned":[]} live.
   - kelly_sizer.py L18-19 returns 0 on API failure (L33-34 skips sample<5): it has never sized anything.
   - meta_label.py L13-21 returns an empty frame on API failure, L64-66 prints "Insufficient data" and exits 0 - this workflow has never trained a model.
   - daily_runs.yml L8-9 is permissions contents: read and no step uploads an artifact, so pruned_picks.json and any model live only in the runner and die with it.
   FIXES: exit 1 on API failure in all three scripts; write pruned_picks.json only when the input read succeeded (never [] as a fallback); upload the outputs as artifacts or commit them. Residual nit: garch_vol.py L13-23 does not flatten a MultiIndex or guard a GARCH fit error, so it alone can red the job - inconsistent with the others but not a false green.

2) swing_screener_daily - SILENT_FAILURE CONFIRMED, by design
   alpha_engine/swing_screener_runner.py returns 404 from main (contents API), so the guard sets module_exists=false and the run step is skipped on every run; 8/8 sampled scheduled runs succeeded (latest 51798145650, 12-25 14:15Z). The run step L90-94 has continue-on-error: true, the artifact upload L113-116 too, and the pick-count step L143-145 too, so a real failure inside the runner could never red the job. The header comment (L10) says it is deliberate until the runner ships. FIX when the runner lands: drop continue-on-error from the run step, keep it on the upload and summary.

3) hierarchical-bayes - SILENT_FAILURE, partial mask
   Run 51883739091 (12-26 02:25Z, success): 4/6 strategies converged (L802-803 "Strategies with a converged fitted model: 4/6", "Converged posterior tables published: 4/6"). Crypto RSI Scout failed the convergence gate with 2 divergent transitions (L608, L619) and st_fear_greed_contrarian with 1 (L697, L710); each prints "not published (issue #2226)". yml L129-134 exits 1 only when ok==0, otherwise it prints ::warning::Partial failure. So a run where half the models did not fit is green. The always() upload L137-141 keeps only converged tables, which is honest, but the badge hides the gap. Residual: no retry at a higher target_accept for the diverging strategies; "Alert on failure" L148 only echoes an ::error the failed step already printed (dead code).

4) hoffman-tracker - SILENT_FAILURE, mild
   Run 51908719847 (12-26 06:23Z, success, 6-hourly). Output is open positions only (3 irb_hoffman longs) - no closed trades yet. The report is printed twice: L284 print(report) and again at L244 when the webhook is unset. get_connection L66-73 falls back to legacy credentials on ANY exception, including a real connection error, so the two cases look identical. Otherwise green.

5) claude-gainer-tracker - SILENT_FAILURE, masked staging
   Run 51920270750 (12-26 08:13Z, success): every step green except the Discord step (skipped, webhook deliberately empty). The 4 named copies were fixed on 12-24 (Step 4 L183-199 now warns per missing file), but Step 6 L245-267 still has five `git add ... || true` lines, L245 being exactly the unmatched-pathspec pattern that was fixed elsewhere: git add exits 128, nothing is staged, `git diff --staged --quiet` says nothing changed, and the step exits 0. safe_push.sh L274 makes a failed push red, so the residue is the staging masks, not the push.

GHACTIONS corpus drift (not fixed, owner's repo): WORKFLOWS/hoffman-tracker/workflow.yml differs from main only by CRLF (diff after tr -d '\r' is empty), and WORKFLOWS/claude-gainer-tracker/workflow.yml is 1,674 B behind - it lacks the 12-24 Step 4 / Step 6 fixes. Main was used as ground truth for this review.

VERDICT: all 5 rows stay open in the sheet as SILENT_FAILURE-class findings with evidence. No code change was made (review only), no PRs opened, and nothing merged. G/R still need the owner to record the verdicts.
