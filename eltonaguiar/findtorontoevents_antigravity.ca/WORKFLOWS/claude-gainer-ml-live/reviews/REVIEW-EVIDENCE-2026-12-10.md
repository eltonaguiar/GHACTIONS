# claude-gainer-ml-live - evidence review 2026-12-10 (supersedes 2026-12-09)

**Verdict: GREEN_VERIFIED**
**confidence HIGH** - the masked failure named by the 2026-12-09 review is gone from the log, and the model-loading side
effect it was masking is visible in the same log.

## Why the verdict moved

The 2026-12-09 review graded this `MASKED`: a `git add claude_gainer_ml/data/` failure (`pathspec ... did not match`) plus
`Nothing to push`, both swallowed. Fixed in PR #1857, which also added an explicit "book stays empty" warning with
threshold diagnostics.

## Evidence (run 48489613829)

- models present at that commit: `claude_rf` 1,167,172 B, `claude_scaler` 1,303 B, `claude_xgb` 1,067,907 B
- runtime output: `[MODEL] Loaded RF + XGB ensemble`, `Coins: top 200 | Threshold: 0.65`

## LOG TRAP - do not grep for the obvious string

The step's fail-open branch **echoes** `::warning::No model .joblib files ...` in **every** log, whether or not that branch
executes. Grepping for `no_models` therefore reports a false skip. The reliable marker is `[MODEL] Loaded`.

## Re-verified 2026-12-10 (run 48491835761)

Dispatched after the least-privilege change (#1920) added `permissions: contents: read` at workflow level - the two
working jobs keep their own `contents: write`. Run conclusion `success`; commit paths unaffected.

## What the next run must show

`[MODEL] Loaded` in the predict step, and no `pathspec ... did not match` in the commit step. If either reappears the
verdict drops back to MASKED.
