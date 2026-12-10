# Workflow lint review — 2026-12-10

Review only; no workflow fix made. At 03:38 UTC, the latest completed main push
run was [48465409612](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48465409612),
attempt 1, success, commit `e08d53b08fe906ea99efba43f5bbfed85c3fcef4`.
Its [actionlint job](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48465409612/job/148876040656)
ran 03:34:35–03:35:21 UTC on a GitHub-hosted runner.

## Verdict: working gate, with a trigger coverage gap

Redacted excerpts below are line numbers from `gh run view RUN_ID --log`,
including its job and step prefixes. No full logs or credentials are stored.

- Lines 251–253: actionlint 1.7.7 matched and checked 421 files. Lines 292
  and 341: the queue contract and pin-floor tests passed 13 and 9 tests.
  Lines 365–366: the dead-endpoint guard scanned 421 active workflows.
- Lines 306–307: 166 silent steps remain against a 190-entry baseline; 24
  baseline entries no longer match. Remove obsolete entries after verifying
  each one; this is existing debt, not a new successful-failure claim.
- Lines 381–403: the advisory reports 32 scheduled workflows with
  `cancel-in-progress: true` and emits a warning. This count alone does not
  prove all 32 should queue: assess writers and their concurrency individually.
- Earlier [run 48456052675](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48456052675)
  failed: log lines 355–365 identify `zero-job-run-guard.yml:49` using
  `actions/upload-artifact@v4` below the v6 floor. The reviewed commit has v6
  at that line, and the later run's nine pin tests pass. This is recovery
  evidence, not proof that all earlier failure causes are resolved.

The [workflow trigger paths](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/e08d53b08fe906ea99efba43f5bbfed85c3fcef4/.github/workflows/workflow-lint.yml#L23-L46)
omit `docs/silent_continue_on_error_baseline.json`, even though the
[ratchet reads it](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/e08d53b08fe906ea99efba43f5bbfed85c3fcef4/.github/workflows/workflow-lint.yml#L131-L143).
A baseline-only change therefore does not trigger this workflow on push or
pull request. Add that path to both filters so edits are checked promptly;
verify with a baseline-only PR. The current actionlint glob is `*.yml`; the
reviewed tree contained no `.yaml` workflow files, but support both extensions
before any are added.

Checkout is shallow (`fetch-depth: 1`); this run completed in 46 seconds.
No cache is configured, and the output here does not establish a cache problem.
No code change or merge was made.
