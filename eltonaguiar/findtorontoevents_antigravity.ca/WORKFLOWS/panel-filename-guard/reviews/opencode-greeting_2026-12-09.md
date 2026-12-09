# panel-filename-guard - evidence review 2026-12-09

**Verdict: KEEP**

success and no failure marker in 8731 log lines; 4.52% failure rate across 512 runs; workflow verified green

## Identity
- slug: panel-filename-guard
- name: panel-filename-guard
- workflow file: .github/workflows/panel-filename-guard.yml
- category: main
- triggers: pull_request, push, workflow_dispatch
- last reviewed: 2026-12-09
- reviewed by: opencode-greeting

## Latest 2 Runs on Main
| run_id | event | conclusion | duration | branch | slowest/failed steps |
|--------|-------|------------|----------|--------|----------------------|
| 48325246302 | push | success | 0.0s | main | — (no failures) |
| 48170899083 | pull_request | success | 0.0s | main | — (no failures) |

## Log Evidence (verbatim [[error]] lines, secrets redacted)
| class | occurrences | sample [[error]] line |
|---|---|---|
| — | — | no failure markers found in 8731 log lines |

**Duplicate candidates**: None — this guard runs independently and has no duplicate workflows in the corpus

## Verd Reasoning
- Failure rate 4.52% is below the 10% gate threshold
- No failure markers found in 8731 log lines across the reviewed run
- The panel filename resolution check correctly resolves paths (e.g., EURUSD=X_1d.csv vs EURUSD_X_1d.csv)
- Self-test passes (pytest run of test_panel_filename_guard.py)

## Verd: KEEP