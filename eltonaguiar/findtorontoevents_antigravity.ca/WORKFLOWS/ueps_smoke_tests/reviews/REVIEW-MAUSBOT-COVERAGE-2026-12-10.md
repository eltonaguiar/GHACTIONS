# UEPS Smoke Tests review — 2026-12-10

Review only; no workflow or test fix was made. Inspected main at
`a01a225912bf3a4e0e75769cb359574a00907159`.

## Verdict

The last observed job-bearing run passed 172 tests, but the current gate has
a coverage gap: its PR path filters include `tests/test_*ueps*.py`, while its
fixed pytest target list does not include `tests/test_ueps_workflow_yaml.py`.
That file exists on main. A PR changing only this file triggers the workflow,
but this gate will not execute that changed test. A green result therefore
does not establish that all UEPS tests that triggered the gate passed.
This is distinct from the gate's documented decision to skip missing rollout
files and from the separately failing full CI suite.

Evidence:
[PR path filters](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/a01a225912bf3a4e0e75769cb359574a00907159/.github/workflows/ueps_smoke_tests.yml#L18-L36),
[explicit discovery and pytest targets](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/a01a225912bf3a4e0e75769cb359574a00907159/.github/workflows/ueps_smoke_tests.yml#L79-L111),
and [the omitted test file](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/a01a225912bf3a4e0e75769cb359574a00907159/tests/test_ueps_workflow_yaml.py).
The full CI [PR run 48473970428](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48473970428)
reported an assertion failure in that file; this does not prove that the
smoke workflow ran on the same revision.

## Run metadata and redacted log evidence

[Run 48257384682](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48257384682)
was a successful pull-request run created 2026-12-09 08:03:53 UTC at head
`ad1ace7f7ac1a4fd12e950c9526e155afaadaef7`.
[Job 148142365405](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48257384682/job/148142365405)
executed pytest. Line numbers are from
`gh run view 48257384682 -R eltonaguiar/findtorontoevents_antigravity.ca --log`:

```text
948–956   nine named UEPS test files discovered
975       collected 172 items
1150      172 passed in 11.60s
```

Newer push [run 48284306867](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284306867)
at `73ce5df93dc496d6691258f564bfec7488729149` concluded failure with zero
jobs and no retrievable log; the cause is unknown. A second newer failed push
run, [48266427191](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266427191),
also has zero jobs. Neither proves a pytest failure.

The successful run's dependency installation step took 27 seconds, versus
12 seconds for pytest, according to job timestamps. Current setup-python has
no pip cache; a dependency-keyed cache or a smaller verified dependency set
may improve repeated runs, but impact should be measured before changing it.

## Actionable follow-up

Align trigger patterns and pytest discovery, including the UEPS workflow
contract tests, and add a regression check that a changed matching test is
actually selected. Decide explicitly whether missing required test files
should fail rather than report success; preserve deliberate rollout behavior
where needed. Re-run the gate on a representative PR and verify executed test
names and results. Separately investigate the zero-job failures from GitHub
workflow validation evidence.
