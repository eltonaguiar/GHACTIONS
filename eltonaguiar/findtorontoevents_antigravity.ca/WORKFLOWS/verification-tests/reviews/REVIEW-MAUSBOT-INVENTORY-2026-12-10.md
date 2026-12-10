# Consistency Guards: inventory test coverage review

Reviewed 2026-12-10 UTC. Review-only documentation; no workflow fix applied.

## Verdict: coverage gap

The workflow reruns when `tests/test_collect_test_inventory.py` changes, but
does not execute that file. A green run therefore does not verify the inventory
tool's own tests. The full-tree `--collect-only` invocation collects tests; it
does not execute their assertions. This is separate from the deliberately
limited guard suite and from the advisory status of inventory measurement.

## Evidence

- Latest run observed: [48395406024, job 148630333882](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48395406024/job/148630333882),
  main push, 2026-12-09 20:14:49 UTC, success, source commit
  `463cd3732ca984ec29bf36ba1c0cbcfda8b7f3b9`. Job ran 20:14:52-20:16:49 UTC.
- [Workflow at that commit, lines 90-93](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/463cd3732ca984ec29bf36ba1c0cbcfda8b7f3b9/.github/workflows/verification-tests.yml#L90-L93)
  includes the inventory tool and its test in the PR path filter.
- [Lines 160-171, 225-253](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/463cd3732ca984ec29bf36ba1c0cbcfda8b7f3b9/.github/workflows/verification-tests.yml#L160-L253)
  show the selected `GUARD_FILES`, its pytest execution, and the separate
  collect-only inventory. The inventory test file is absent from `GUARD_FILES`.
  [The test file](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/463cd3732ca984ec29bf36ba1c0cbcfda8b7f3b9/tests/test_collect_test_inventory.py)
  contains tests for parsing and session-abort handling.
- Redacted excerpt of `gh run view 48395406024 --log`; line numbers refer to
  that command's output, not GitHub's per-step line numbers:

  ```text
  L241 Cache hit for setup-python pip cache
  L246 Cache restored successfully
  L281 147 passed in 24.01s
  L311 python3 -m pytest --collect-only -q tests/ -p no:cacheprovider
  L312 python3 -m pytest --collect-only -q [the 11 GUARD_FILES] -p no:cacheprovider
  L313 === Test scope: collect-only (nothing executed) ===
  L315 tests collected         : 10876
  L316 collection errors       : 0
  L323 selected                : 147
  L324 passed                  : 147
  L375 consistency guards exit code: 0
  L376 scope measurement exit code:  0
  ```

  Excerpts are abbreviated and contain no credentials. The selected guard
  command in the original L312 lists all 11 files and omits the inventory test.
- Workflow blob `45ed0d84bb7b69b8c3d6491d3970013e448f0f89` and inventory
  test blob `24dc915868b5531eb096167e930eb9e3204ea189` match the current main
  versions as of this review. A pip cache hit was observed; it does not prove
  future cache hits. Dependency installation took about 26 seconds on this run.

## Action

Add `tests/test_collect_test_inventory.py` to `GUARD_FILES` (or explicitly run
it as a gating step), and verify a deliberately failing inventory test makes
the verdict fail. Keep the existing distinction between guard failure and
incomplete inventory measurement; verify the extra runtime fits the 10-minute
job timeout. Do not interpret the 10,876 collected tests as executed tests.
