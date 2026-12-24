# PR #2627 — `test(interpreter-sentinel): make the manifest-count assertion able to fail`

- **Tick:** T323, 2026-12-24 11:33–11:42 EST (16:33–16:42Z)
- **PR:** eltonaguiar/findtorontoevents_antigravity.ca #2627, head `fix/interpreter-sentinel-dead-assert`, +9/−1,
  one file: `tests/test_ci_interpreter_sentinel.py`
- **Verdict:** **APPROVE** — the change is live against its stated subject; one stated rationale is false as measured;
  the copy-vs-workflow gap it does not close is filed as #2636.
- **Recorded at:** PR comment `#issuecomment-8039697665` (2026-12-24T16:36:27Z, 4,288 chars, read back byte-identical),
  issue #2636.
- **Not merged.** No push to the PR branch.

## What was measured (not read)

Harness: LF tree built from `origin/main` via `git show FETCH_HEAD:<path>`
(`tests/test_ci_interpreter_sentinel.py` sha256 `fbe97100872d`, `ci/interpreter_sensitive_tests.txt` `787453036df0`,
`.github/workflows/ci-tests.yml` `551f6fbad42d`), Python 3.14.10 / pytest 9.2.0,
`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`. Between arms only the reviewed line differs (asserted at byte level).

Baseline, whole module: **12 passed** on main's file, **12 passed** on the PR's file — no red-by-construction.

Mutation matrix, `-k committed_manifest`, mutation applied identically to both arms:

| mutation | main (old: `… in proc.stdout or files`) | PR (new: `… in proc.stdout`) |
|---|---|---|
| none | pass | pass |
| idiom echoes `${#FILES[@]} + 1` | pass → **DEAD** | fail → `assert 'sentinel files: 4' in 'sentinel files: 5\n'` |
| idiom echoes hardcoded `4` (== real count) | pass | pass |

`CAUGHT` for the defect class the line exists for. The old operand ordering (`in` binds tighter than `or`, right
side evaluated only when the left is False, `returncode == 0` already implies non-empty `files`) is confirmed
dead, and `body[:200]` becomes reachable.

## Claim that does not hold

The body asserts the two readers "can genuinely disagree (whitespace, `\r`, a comment that only one of them treats
as a comment)". 14 manifest shapes run through the real idiom (MSYS bash 5.3) and the test's own
`_manifest_entries()`: canonical, duplicate, trailing spaces/tabs, CRLF, blank + whitespace-only, space- and
tab-indented comments, no trailing newline, leading-space entry, lone-`\r` separated, form-feed separated,
NBSP-indented comment, UTF-8 BOM, duplicate-with-trailing-spaces. **Reachable (rc==0 AND counts disagree): 0/14.**
The four shapes that make the readers diverge exit **1** at the `-f`/grep stage — caught by the
`returncode == 0` assertion two lines earlier. Honest description: it cross-checks the idiom's own count, not
two readers that can disagree.

## Gap it does not close (filed #2636)

`_SELECT_IDIOM` is a hand-copy of the workflow step. `git grep 'sentinel files:'` matches only the test file
(`:140`, `:183`, `:197`); the live step prints `interpreter sentinel: N file(s) under Python …`. Four divergences
(missing-manifest guard, `$MANIFEST` in the error text, the `/tmp/sentinel_files` handoff, different echo) with no
test tying the copies together — so editing the workflow's `sed`/`grep` keeps 12/12 green while changing what the
3.11 leg selects.

## Correction to the PR's Verification section

The three local failures are **not** CRLF. Bytes were LF on all three files and the run still gave
`3 failed, 9 passed` with `sed: can't read : No such file or directory`, because a bare `bash` resolves to
`C:\Windows\System32\bash.exe` (WSL) — System32 precedes PATH in CreateProcess search order, so `/usr/bin/sed`
receives an unexpanded argument. Routing argv[0] to `C:\Program Files\Git\usr\bin\bash.exe` (harness conftest,
one line, recorded in this tick's scratch tree) turns the identical bytes into `12 passed`. Ubuntu CI has one
`/bin/bash`; nothing in the PR needs changing, but the CRLF explanation will mislead the next Windows runner.

## What the next run must show

- `interpreter sentinel (3.11)` and the three 3.12 shards green on the merged sha (they are green on head today).
- If #2636 lands first, the sentinel module must still be 12 passing and the new copy-drift test must fail when the
  workflow's `sed -e 's/\r$//'` line is removed.
