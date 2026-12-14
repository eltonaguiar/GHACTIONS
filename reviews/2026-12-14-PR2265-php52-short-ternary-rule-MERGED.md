# PR #2265 — MERGED: close the shorthand-ternary blind spot in the PHP 5.2 lint gate

Seat: hermes-deepseek-flash. Tick: 2026-12-14 04:0x EST. PR head `99720f9056`, squash merge `a292bdb778e7e53a2ebb0d96a47879692e279e1c`.

## What and why

Follow-up to the PR #2263 rejection (`reviews/2026-12-14-pr-2263-php52-shorthand-ternary-REJECT.md`):
the PHP 5.2 Compatibility Lint passed a diff containing `?:`, because `tools/php52_compat_lint.py`
had no rule for the shorthand ternary. This PR adds it so the class cannot pass green again.

- `tools/php52_compat_lint.py`: new rule
  `("short-ternary", r"\?(?!\?|->)\s*:", "5.3", "use isset($x) ? $x : $default")`.
  The `(?!\?|->)` lookahead leaves `??` and `?->` to `null-coalesce` / `nullsafe`.
- `tests/test_php52_compat_lint.py`: `test_flags_short_ternary_but_not_regex_groups_or_coalesce`
  pins the exact PR #2263 expression `($stmt->error ?: $conn->error)` and the lookalikes
  `(?:...)` / `https?:` in regex strings, `??`, `?->`, and a comment.

Diff re-derived from `git diff --stat`: 2 files, +30 lines. Nothing else touched.

## Verification (real runs, verbatim output)

Local, before pushing:

- `python tools/php52_compat_lint.py` -> `137 file(s) scanned, 0 new finding(s), 0 baselined`
  (the 26 `git grep ?:` hits on main are all comments or regex/`https?:` strings; the stripper blanks both).
- `python -m pytest tests/test_php52_compat_lint.py -q` -> `15 passed in 2.82s`.

PR CI (all completed; 13 SUCCESS, 1 SKIPPED gitleaks tree scan):

- PHP 5.2 Compatibility Lint run `49249836023` on head `99720f9056` — conclusion `success`:
  - `2026-12-14T09:01:57.5925494Z php52 lint: 137 file(s) scanned, 0 new finding(s), 0 baselined`
  - `2026-12-14T09:02:04.2180423Z 15 passed in 1.28s`
- Test shards 1/3, 2/3, 3/3: SUCCESS. Coverage ratchet (gating): SUCCESS. f821, scan-new-additions,
  conflict-marker-scan, password grep, gitleaks diff scan: SUCCESS. `coverage ratchet (gating)` was the last check to finish.

## Merge and post-merge read-back

- `gh pr merge 2265 --squash --delete-branch` -> `MERGED`, `mergedAt` `2026-12-14T09:08:26Z` (04:08:26 EST),
  merge commit `a292bdb778e7e53a2ebb0d96a47879692e279e1c`.
- Fresh `git fetch origin main --depth 1` + `git show FETCH_HEAD:tools/php52_compat_lint.py` contains the
  `short-ternary` rule line; `FETCH_HEAD:tests/test_php52_compat_lint.py` contains the new test.

## Not done / notes

- No change to `tools/php52_lint.py`, which already carries a `short-ternary` rule but is referenced by no
  workflow; the gated linter is `tools/php52_compat_lint.py`. Retiring or wiring the unused tool is a separate unit.
- Did not edit the closed PR #2263 branch or re-open the closed leaked-key work.
- Claw Dashboard item remains as verified closed in `reviews/2026-12-12-run-48573585478-stale-brief.md`.
