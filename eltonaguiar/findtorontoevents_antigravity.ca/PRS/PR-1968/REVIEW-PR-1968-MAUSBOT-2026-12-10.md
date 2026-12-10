# PR 1968: rsi5070 backticks inside a double-quoted python -c

Reviewed 2026-12-10, PR head `2d941f9ee8e3ffbbc44343217302f36a27208555`.
Verdict: **CLEAN — merge after `test (3.12)` finishes** (comment-only fix, no logic change).
No merge performed by this pass.

## 1. Claimed defect and whether it is still on main

Claim: the schema-check step runs `python -c "…"` in DOUBLE quotes. A comment inside that
Python block used backticks: `` # the `'-'`/`None` convention … ``. Bash performs command
substitution on backticks inside double-quoted strings, so the shell tried to execute `'-'`
and `None`.

Confirmed on `main`: `.github/workflows/rsi5070-forward-snapshot.yml` line ~122 is inside the
double-quoted `python -c` block starting at line 115 and still carries the backticked comment.
Evidence from run 48254807528 cited in the PR: `sh: line 3: -: command not found` and
`sh: line 3: None: command not found`, while the Python still ran and the run concluded
success — false-success noise in a fail-loud step.

## 2. Does it fix it

Yes. The diff replaces the backticked tokens with plain quotes in that one comment. I checked
the whole file for remaining backticks inside `python -c` blocks: the other backticks are in
YAML `#` comments (not executed) and in shell `#` comments inside `run: |` (bash does not
expand comments), plus one single-quoted `python -c` on line 219 (single quotes do not expand
backticks). No remaining command-substitution hazard in this file.

## 3. Risks

None beyond a comment. No logic, no inputs, no permissions touched. The added
`updates/2026-12-09-rsi5070-backtick-commandsubstitution.md` is documentation only.

## 4. Duplicate

`duplicate_of: null`. Only open PR touching this workflow. The defect is not fixed on `main`.

## Checks at review time

All checks SUCCESS except `test (3.12)`, which was still IN_PROGRESS; Gitleaks PR diff and
actionlint green. Re-check that job before merging.
