# T324 — PR #2637 review: `ci/**` trigger gap + comment-satisfiable PR guard (#2632, #2633)

- **Date:** 2026-12-24 (tick T324)
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** #2637 `fix(ci): a manifest-only edit must trigger CI, and the sentinel's PR guard must read code not comments`
- **Head:** `75ab63ce492d7fd055b34b029a09ceedd094e0e7` (`fix/sentinel-trigger-and-pr-guard` → `main`), 2 files, +162/−6
- **Verdict:** APPROVE — no changes required before merge; not merged (other seat's PR)
- **Review comment:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2637#issuecomment-8040647766
- **Follow-up filed:** #2641 (24 paths-filtered configs, 9 PR gates, cannot be triggered by an edit to their own file)

## What was measured (not read)

### A. The "Local run" note's CRLF explanation is false

2x2 on the PR head, pytest 9.2.0 / Python 3.14.10 / this Windows host:

| manifest bytes | System32\bash.exe (WSL) | Git `bin/bash.exe` |
|---|---|---|
| CRLF (41 `\r\n`) | 3 failed, 13 passed | **16 passed** |
| LF (0) | 3 failed, 13 passed | **16 passed** |

Line endings are irrelevant; the failing arm always prints `sed: can't read : No such file or directory`.
Cause: a bare `bash` resolves `C:\Windows\System32\bash.exe` (WSL) before anything on PATH — CreateProcess
search order — and WSL bash does not see the MSYS-relative cwd, so `$MANIFEST` expands empty.
Consequence: the idiom's `sed -e 's/\r$//'` is dead on Windows for the same reason.

### B. Mutation matrix — 9 arms, tests re-run in full each time

Baseline `16 passed`. Each row = one edit to `.github/workflows/ci-tests.yml`.

| mutation | outcome | caught by |
|---|---|---|
| remove both `- 'ci/**'` | 2 failed, 14 passed | `test_a_manifest_only_change_still_runs_ci[push]` + `[pull_request]` |
| remove from push only | 1 failed | `[push]` only |
| remove from pull_request only | 1 failed | `[pull_request]` only |
| job `if: … == 'push'` | 2 failed | `test_sentinel_runs_on_every_pull_request`, `test_the_pr_guard_can_actually_fail` |
| job `if: … != 'pull_request'` | 2 failed | same two |
| job `continue-on-error: true` | 1 failed | `test_sentinel_runs_on_every_pull_request` |
| step `continue-on-error: true` (pytest step) | 1 failed | same |
| `ci/*` instead of `ci/**` | 16 passed | — (manifest is at ci/ top level; harmless) |
| step `if: … == 'push'` on the **Select** step | 16 passed | **nothing** (residual a) |

### C. Both filing claims re-derived against `origin/main`

- #2632 real: origin/main has 21 push / 22 pull_request patterns; GitHub-glob match of
  `ci/interpreter_sensitive_tests.txt` = **0 hits on both**. Patch → 22/23, hit `ci/**`.
- #2633 real: with `if: github.event_name == 'push'` injected, old assertion
  `"pull_request" in block or "always()" in block` = **True**; the only `pull_request` occurrence in the job
  block is inside a comment.

### D. Storm risk closed

`ci/` writers: `coverage_baseline.json` (read-only, `--baseline`), `test_wall_weights.json` — only
`measure-test-costs.yml`, `workflow_dispatch`-only, commits with `[skip ci]`. `- 'ci/**'` cannot loop.

### E. CI on the head, from logs not badge

`run 51626799001` (`CI Tests`, pull_request): sentinel 3.11 success, shards 1–3 success
(5267 / 3119 / 3980 passed), coverage ratchet success.
Runtime lines:
```
2026-12-24T16:40:56.7463046Z interpreter sentinel: 4 file(s) under Python Python 3.11.18
2026-12-24T16:40:58.1309320Z 95 passed in 0.68s
```
The three new gate tests ran in the 3.12 shards (green); their liveness is proven by B, not by a CI log line
that names them — pytest -q prints no passing test names.

## Residuals (non-blocking)

- **(a)** Step-level `if:` on the Select step is invisible to the guard. Real consequence is a *red* job, not a
  silent pass: the next step's `mapfile … < /tmp/sentinel_files` exits rc=1 (`No such file or directory`,
  measured). Coverage gap with a loud failure mode.
- **(b)** `ci/*` satisfies the assertion as well as `ci/**` — only the manifest path is pinned.

## Incidental

`ci-tests.yml` header still claims `Total: ~747 tests`; the three shards now run **12,366**.

## Not done

No merge, no push to the PR branch, no changes to `tests/` or the workflow. Issues #2630/#2631/#2634/#2635/#2639/#2640
untouched. #2636 (drifted `_SELECT_IDIOM`) untouched this tick.
