# T325 — PR #2642 review: the sentinel suite now executes the deployed select step (#2636)

- **Date:** 2026-12-24 (tick T325), 12:44–13:0x EST
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** #2642 `test(interpreter-sentinel): execute the deployed select step, not a private copy (#2636)`
- **Head:** `6dd6dd5f22fdb7474223cfdfcc506e486ca5fe6f` (`fix/2636-sentinel-step-single-writer` → `main`), 1 file, +106/−40
- **Verdict:** **APPROVE** — tests-only, no workflow or production change; not merged (other seat's PR)
- **Closes:** #2636 (verified: `_SELECT_IDIOM` is gone and the tests read the YAML)
- **Residuals filed:** #2645 (Run step still untested + negative control can pass vacuously)

## A. The defect was real on main (`580d643baab3`, `ci-tests.yml` 0 CRLF)

`git grep 'sentinel files:'` → 3 hits, all in `tests/test_ci_interpreter_sentinel.py`; the deployed step at
`ci-tests.yml:623` prints `interpreter sentinel: ${#FILES[@]} file(s) under Python ...`. So the old assertions
parsed a string the sentinel never emits. Independently confirmed: main's suite is **12 tests**, head's is **15**.

## B. Mutation matrix — 9 arms, full suite re-run per arm (Python 3.14.10, pytest 9.2.0)

Baseline `15 passed`. Each row = one edit to `.github/workflows/ci-tests.yml`, file restored byte-identically
(`sha256` compare) between arms.

| mutation on the deployed select step | outcome | caught by |
|---|---|---|
| M1 drop trailing-space strip `sed -e 's/[[:space:]]*$//'` | 2 failed | `test_a_valid_manifest_selects_every_non_comment_line`, negative control |
| M2 drop CR strip `sed -e 's/\r$//'` | **15 passed** | **nothing** (residual a) |
| M3 drop the `[ ! -f "$MANIFEST" ]` guard | 1 failed | `test_the_missing_manifest_guard_is_covered` |
| M4 drop `printf '%s\0' … > /tmp/sentinel_files` | 1 failed | `test_the_committed_manifest_passes_the_same_idiom` (handoff assert) |
| M5 weaken comment filter to `grep -vE '^$'` | 3 failed | empty-manifest + valid-manifest + committed-manifest |
| M6 rename the step | 6 failed | extractor assert (loud) |
| M7 `run: \|` → `run: >` | 6 failed | extractor assert (loud) |
| M8 replace the selector with a no-op echo | 6 failed | extractor `assert "mapfile" and "MANIFEST"` (loud) |
| M0 baseline | 15 passed | — |

### Residual a — M2 survives, and it is the other half of the issue's own example

#2636's motivating sentence names *two* lines ("dropping `s/\r$//` or the trailing-space strip"). The
trailing-space one is now caught; the CR one is not, because every fixture manifest is written LF, so the
`sed -e 's/\r$//'` stage is never exercised. Consequence is fail-closed, not a silent green: a CRLF manifest
without the strip yields `tests/test_a.py\r`, `[ -f ]` fails, and the job goes red. So this is a coverage gap,
not a bypass. One-line fix: a fixture whose manifest bytes carry CRLF.

### Residual b — the *consumer* step is still untested (same class as #2636, one step down)

`ci-tests.yml:626-633` (`mapfile -d '' -t FILES < /tmp/sentinel_files` → `pytest "${FILES[@]}"`) has no test.
Measured on the PR head:

| mutation on the Run step | outcome |
|---|---|
| `pytest "${FILES[@]}"` → `pytest "${FILES[0]}"` (only the first selected file runs under 3.11) | **15 passed** |
| `pytest "${FILES[@]}"` → `pytest tests/` (whole suite instead of the manifest) | **15 passed** |
| handoff `printf '%s\0'` → `printf '%s\n'` | 1 failed (caught — the handoff equality assert) |

So a PR can narrow what the 3.11 leg actually tests to one file with the suite fully green. That is the same
"producer tested, consumer not" shape as #2636, and it is worth its own unit (#2645).

### Residual c — the negative control can pass vacuously (proved)

`test_the_suite_executes_the_deployed_step_not_a_private_copy` asserts `bad.returncode == 1` but not *why*.
With no manifest present, both the intact and the mutated body exit `rc=1` printing
`$MANIFEST is missing, so the 3.11 tripwire cannot run`. The test only avoids that by accident: the preceding
`ok = _run_idiom(..., body=None)` call writes the manifest into the same `tmp_path`, while `body=mutated`
deliberately skips writing it. Proof: delete the two `ok` lines from the test and it still passes —
`1 passed in 0.86s` (mutation of the test itself survives). A refactor that reorders the calls, or a helper
signature change that stops writing the manifest, turns the control into a tautology. Fix: assert on the
message (`manifest names a missing file`) or write the manifest in both arms.

### Residual d — `test_no_second_copy_of_the_selector_is_kept_in_this_file` is name-only

`assert "_SELECT_IDIOM" not in globals()` catches a re-added global by that exact name and nothing else; a new
copy called `_SELECTOR_COPY` passes. Advisory only — the real guard is that the other tests now read the YAML.

## C. The PR's own note is wrong again about the cause: it is not CRLF

PR body: *"Main's copy still fails locally on this host's CRLF-heredoc artifact"*; `_bash_step` docstring:
*"MSYS (Git-bash on Windows) hands a native caller's argv through its path converter"*. 2x2, main's suite
(`_SELECT_IDIOM` present) and the PR's suite, `bash` resolved by explicit path:

| suite | line endings | `bash` = WSL (`System32\bash.exe`) | `bash` = Git `usr/bin/bash.exe` |
|---|---|---|---|
| main (copy) | LF (file is LF: 0 `\r\n`) | 3 failed, 9 passed | **12 passed** |
| main (copy) | CRLF (215 lines) | 3 failed, 9 passed | **12 passed** |
| PR #2642 | LF | **15 passed** | **15 passed** |

Line endings change nothing; which `bash` wins CreateProcess search order changes everything. `bash -c` argv
probe: `X=abc; echo "[$X]"` → `[]` under WSL, `[abc]` under Git-bash — i.e. Git-bash's argv is fine and the
mangling belongs to the WSL interop layer, the opposite of the docstring's claim. A bare `bash` on this host is
WSL (this PATH has `C:\Windows\System32` ahead of `C:\Program Files\Git\bin`).
The mitigation itself (body on stdin, `bash -e -s`) is correct and worth keeping — only the stated cause is wrong.

**Bonus, unclaimed by the PR:** main's suite is *host-dependent* — red under the default `bash`, green under
Git-bash. The PR's suite is green under both. That is a real portability improvement the description does not
mention.

## D. CI evidence from the runtime log, not the badge

Run `51632801205` (head `6dd6dd5f`), job `interpreter sentinel (3.11)` = `159596008877`:

```
2026-12-24T17:18:16.9859406Z interpreter sentinel: 4 file(s) under Python Python 3.11.18
2026-12-24T17:18:17.0017549Z Python: Python 3.11.18
2026-12-24T17:18:18.4561359Z 95 passed in 1.06s
```

13 checks, 12 pass + 1 skipped (`Gitleaks tree + recent commits scan`, skipped by design on a PR).
`ruff check` / `ruff format --check` clean under the repo's `ruff.toml` (rc=0 both), matching the PR's claim.

## E. Decision

APPROVE. It removes the second writer of the manifest-selection logic, and 7 of 9 workflow mutations now go
red where before the suite was green against a private copy. Residuals a–d are coverage honesty issues, not
blockers, and none of them can produce a silent green in CI today (a, b and the vacuity risk all need a
mutation that a human reviewer would see in the diff of the step body).
