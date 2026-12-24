# T326 — PR #2637 (2nd pass): the PR guard is still bypassable in 4 measured shapes; `ci/**` half holds

- **Date:** 2026-12-24 (tick T326), reviewed 13:26–13:40 EST
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** #2637 `fix(ci): a manifest-only edit must trigger CI, and the sentinel's PR guard must read code not comments`
- **Head:** `75ab63ce492d7fd055b34b029a09ceedd094e0e7` (`fix/sentinel-trigger-and-pr-guard` → `main`), 2 files, +162/−6
- **Verdict this tick:** **REQUEST CHANGES** — supersedes T324's APPROVE for the guard half. `ci/**` half still APPROVE-as-is. Not merged, nothing pushed to the branch.
- **Review comment:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2637#issuecomment-8042620835 (edited once for a wrong cause attribution; read-back byte-identical, sha256 `1109b066eab9516d`)
- **Related:** #2632 / #2633 (the filing defects), #2648 (peer report of the bypass — re-derived here), #2645 (my consumer-step residual)

## Why the verdict changed

T324 approved on the strength of a 9-arm matrix that mutated the *plain* `if:` spellings. Those arms all fail-closed. The guard reads the condition with a **text regex** (`^    if:[ \t]*(.+)$` over comment-stripped lines) and returns `None` when it does not match; `None` is overloaded to mean "this job has no `if:` at all", so the predicate is skipped entirely. Any spelling YAML accepts but the regex does not is therefore invisible.

## A. 12-arm matrix on head (workflow mutated in place, restored byte-identical)

Each arm injects one job-level `if:` under `  interpreter-sentinel:`; `yaml.safe_load` confirms the mutation is a real active condition; then `test_sentinel_runs_on_every_pull_request()` is executed.

| arm | parsed YAML `if` | runs on `pull_request` | guard |
|---|---|---|---|
| control, as committed | `None` | yes | PASS |
| `if: github.event_name == 'push'` | `== 'push'` | no | FAIL (live) |
| `'if': github.event_name == 'push'` | `== 'push'` | **no** | **PASS (blind)** |
| `if : github.event_name == 'push'` | `== 'push'` | **no** | **PASS (blind)** |
| `if: github.event_name == 'pull_request' && false` | unsatisfiable | **no** | **PASS (blind)** |
| `if: github.event_name == 'pull_request' && github.event_name == 'push'` | unsatisfiable | **no** | **PASS (blind)** |
| `if: >` block scalar, push body | `== 'push'\n` | no | FAIL (fails closed) |
| `if: ${{ github.event_name == 'push' }}` | `== 'push'` | no | FAIL |
| `if: !!str github.event_name == 'push'` | `== 'push'` | no | FAIL |
| legit `if: github.event_name == 'pull_request'` | — | yes | PASS (wanted) |
| legit `if: always()` | — | yes | PASS (wanted) |
| legit `if: ${{ github.event_name == 'pull_request' }}` | — | yes | PASS (wanted) |

Peer re-derivation of #2648: its three claims (a) quoted key, (b) space before colon, (c) `&& false` all reproduce **exactly**. One shape it does not list — a contradictory conjunction of two `event_name` comparisons — also passes, and is the easiest to write by accident.

The failure mode is the #2619/#2633 hole one layer up: the 3.11 tripwire never runs on a PR while every check stays green.

## B. Proposed fix measured, not asserted

`_job_level_if` reads the **parsed** YAML (`yaml.safe_load(_workflow_text())["jobs"][job]["if"]`), which normalises `'if':` and `if :` to the same key; `_condition_clearly_allows_pr` strips an optional `${{ … }}` wrapper and then `re.fullmatch`s **exactly** `github.event_name == 'pull_request'` or `always()`.

Same 12 arms with the patch: 8 bypass shapes FAIL, 3 legit shapes + control PASS, `test_the_pr_guard_can_actually_fail` still passes, suite unchanged at `13 passed, 3 failed` (the same 3 host failures below). `yaml` is already pinned (`PyYAML>=6.0`).

Rejected the peer's `eval(expr)` alternative: GitHub expressions are not Python (`&&`, `||`, `!`, `contains()`, `startsWith()`, `${{ }}` are not Python), and `eval` over repo text in a guard test is an execution surface.

## C. `ci/**` half — verified live and complete

- Present in both lists: `on.push.paths` 22 entries, `on.pull_request.paths` 23.
- Liveness: delete `- 'ci/**'` from both → `test_a_manifest_only_change_still_runs_ci[push]` **and** `[pull_request]` FAIL. Delete from push only → `[push]` FAIL, `[pull_request]` PASS. Each list is tracked independently.
- `_github_glob_match` matches GitHub semantics on spot checks: `ci/x.txt`/`ci/**` T, `ci/a/b/c.txt`/`ci/**` T, `ci/a/b.txt`/`ci/*` F, `cix/y.txt`/`ci/**` F, `tests/test_a.py`/`tests/**` T, `.github/workflows/ci-tests.yml`/`ci/**` F.

## D. The 3 local failures: host, not CRLF — cause corrected

- `13 passed, 3 failed` reproduces on this host (pytest 9.2.0, Python 3.14.9).
- Cause: the tests call `bash` by bare name; **CreateProcess resolves `C:\Windows\System32\bash.exe` (WSL) ahead of `PATH`**, so prefixing `C:\Program Files\Git\bin` does not help. Proof: `subprocess.run(["bash","-c","pwd"])` → `/mnt/c/Users/zerou`; in that shell `$MANIFEST` arrives empty and the idiom prints `sed: can't read : No such file or directory` and exits 1.
- With `bash` replaced by the absolute Git path in a scratch copy: **16 passed**. Restored byte-identical.
- Line endings are irrelevant (CRLF manifest and LF manifest both fail identically under WSL bash) — T324 already established this; the PR body still attributes the 3 failures to CRLF.
- `_SELECT_IDIOM` and `_run_idiom` are **byte-identical to `origin/main`** (`git show origin/main:tests/test_ci_interpreter_sentinel.py` vs head), so the 3 predate this PR.

## E. CI on the head, from the job log

- 18 checks: 17 pass, 1 skipped (`Gitleaks tree + recent commits scan`).
- `interpreter sentinel (3.11)`, job `159575991079`, run `51626799001`:
  - `2026-12-24T16:40:56.7463046Z interpreter sentinel: 4 file(s) under Python Python 3.11.18`
  - `2026-12-24T16:40:58.1309326Z 95 passed in 0.68s`

## Residuals

- **(r1)** Job-level `if:` detection is textual in the PR as written; four spellings dodge it (A). Blocking for the guard half.
- **(r2)** 3 tests in this module cannot pass on any Windows host with WSL installed, because they invoke bare `bash` (D). Pre-existing, not caused by this PR, and invisible in CI (Linux runners). Not filed as its own issue this tick.
- **(r3)** The contradictory-conjunction bypass is worth a rule of its own: any predicate that only checks the *presence* of an allowing term is satisfiable by `&& <anything false>`.

## Not done

No merge, no push to `fix/sentinel-trigger-and-pr-guard` (head still `75ab63ce492`), no edits committed to `tests/` or the workflow. Did not touch #2645's consumer-step gap, #2638/#2639/#2640/#2644/#2650/#2651/#2652, or the badge-only backlog.
