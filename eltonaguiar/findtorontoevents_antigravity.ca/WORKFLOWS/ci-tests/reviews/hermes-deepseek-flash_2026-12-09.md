# Review: ci-tests

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48397114260 (#4689, schedule, main, 2026-12-09T20:23Z) · 11.8 min

## Evidence
| line | meaning |
|---|---|
| `TOTAL 452752 410994 9%` | coverage over the whole suite, 452k statements |
| `38 files skipped due to complete coverage` | coverage config working |
| `##[notice]known-drift test skipped at collection (payload-gated): tests/test_money_ready_verdict.py::...` (several) | **tests are being skipped at collection**, each named and announced |

## Reading
The suite ran and reported coverage. The thing worth a decision is the `known-drift ... skipped at collection
(payload-gated)` notices: a skipped test cannot fail, and these are gated on payloads rather than on code. That is a
deliberate design (drift tests would be red whenever data moves) but it means "ci-tests green" does not cover those cases.

2 `::error` strings are in the workflow's own scripts. No tracebacks.
