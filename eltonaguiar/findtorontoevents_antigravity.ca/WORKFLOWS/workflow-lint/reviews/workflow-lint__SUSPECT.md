# workflow-lint.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Prior: Q1 808 runs 818min 15.35% fail timeout:28 failed_step:7
Note: push failures on `fix/ml-retrain-requirements-pin` ignored per brief (known 0-job conflict-marker phantom).

## Latest failing run (main)
- Run 48262944944, push, failure, 2026-12-09T08:39:38Z, job `actionlint` (148161140192)
- Failed step = silent-continue-on-error ratchet (`tools/silent_continue_on_error.py --verify`), 5 new unannotated `continue-on-error` steps:
  > `##[error]alpha-engine-live.yml job alpha-engine step 26 (Run CryptoPanic + F&G signals) swallows its failure with no annotation and no '# silent-ok:'`
  > `##[error]alpha-engine-live.yml … step 36 (ML Training Accelerator) …`
  > `##[error]alpha-engine-live.yml … step 43 (Auto DNA Mutator (mutate before kill)) …`
  > `##[error]alpha-engine-live.yml … step 51 (Pipeline Health Monitor) …`
  > `##[error]baby-strat-forward-paper.yml job forward-monitor step 8 (Run incubator strategies …) …`
  > `##[error]Process completed with exit code 1.`
- Same-bucket main push failures earlier today: 48259364151 (08:16), 48258880033 (08:13), 48258368681 (08:10). Actionlint step itself passed (`239 silent, 47 annotating (286 total), baseline 239` line is from this step's tooling).

## Current status — peer fix VERIFIED on main (honest check)
- After 08:39 failures: **48276769864 success 10:01:18Z, 48277232855 success 10:03:58Z, 48277590817 success 10:05:59Z (main push)**; PR run 48276454411 success 09:59:35Z. One PR-branch run in_progress at check time.
- Verdict: **RECOVERED today** — the 5 steps were annotated/baselined between 08:39 and 10:01 (fix landed on main; subsequent pushes green). The gate worked as designed (failed_step bucket, not a lint-tool flake).

## YAML facts
- No schedule; push + pull_request on workflow paths / actionlint.yaml / gate tests; concurrency `workflow-lint-${ref}`, cancel-in-progress:**true** (read-only lint, deliberate — newest wins); job timeout-minutes:10; permissions contents:read.
- actionlint 1.7.7 pinned binary (not Docker), shellcheck disabled; `MIN_FILES=300` empty-glob guard; contract test + pin ratchet + minute-0 cron guard + dead-endpoint guard steps.
- `continue-on-error:` count = 0 in this file.

## Root cause / disposition
- Root cause was upstream content (new silent maskers in alpha-engine-live/baby-strat-forward-paper), not this workflow. **Disposition: RECOVERED, no change to workflow-lint.yml.** Watch: Q1 timeout:28 likely checkout of ~53k files (log shows `Updating files: 76% (40467/53245)`) under the 10-min cap — only revisit if timeouts recur; draft would be shallow/partial checkout, not needed now.
