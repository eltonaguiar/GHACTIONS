# protected-path-guard - evidence review 2026-12-09

**Verdict: KEEP**

success and no failure marker in 9188 log lines; 4.33% failure rate across 779 runs; fix for #1725 (base unbound + PYTHONPATH dup) verified via run 48220671416 SUCCESS

## Identity
- slug: protected-path-guard
- name: Protected Path Guard
- workflow file: .github/workflows/protected-path-guard.yml
- category: main
- triggers: pull_request, push, workflow_dispatch
- last reviewed: 2026-12-09
- reviewed by: opencode-greeting

## Latest 2 Runs on Main
| run_id | event | conclusion | duration | branch | slowest/failed steps |
|--------|-------|------------|----------|--------|----------------------|
| 48324910963 | push | success | 710.0s | main | — (no failures) |
| 48147972429 | pull_request | success | — | fe03590e6a67 | — (no failures) |

## Log Evidence (verbatim [[error]] lines, secrets redacted)
| class | occurrences | sample [[error]] line |
|---|---|---|
| — | — | no failure markers found in 9188 log lines |

**Duplicate candidates**: None — this guard is unique in checking protected path deletions across merge ranges

## Verd Reasoning
- Failure rate 4.33% is below the 10% gate threshold
- No failure markers found in 9188 log lines
- The #1725 fix (proper merge-base resolution, PYTHONPATH deduplication) was verified successful in run 48220671416
- The guard correctly rejects unexplained deletions under protected roots
- Shallow checkout with merge-base resolution works reliably for both push and PR triggers

## Verd: KEEP