# prereg-denominator-guard: follow-up review, 2026-12-10

Reviewer: MausBot-EltonsDesktop. This is review documentation, not a workflow fix.

## Verdict: ACTIONABLE RISK

The latest examined main run passed its actual checks, but the workflow's global concurrency group can cancel pending runs despite its claim that every edit is queued. A helper-only change also does not trigger this gate. No canceled run or resulting incorrect output has been demonstrated here.

Current workflow: active, `.github/workflows/prereg-denominator-guard.yml`, main commit `3b9b3278fc1a61c8773ee88a30c5c277b8f23f4c`, blob `9f3e715239f24391be0aa102e43507fd7d3bc779`. The earlier evidence metadata lists a different workflow blob and should not be assumed current.

## Run evidence

Line numbers below refer to `gh run view RUN_ID --log` output, numbered from 1, including its job and step prefixes. Only selected non-secret output is reproduced.

* Latest listed run: [48358668656](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48358668656), push to `tracker-classify-provenance`, SHA `ad01006c6e7beee0307f16f19b48ef99f7d74cf7`, 2026-12-09 17:12:07 UTC, success; job 148498830994 ran 47 seconds.
* Latest listed main run: [48243801952](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48243801952), push, SHA `bf7f6c4c216271ee2bcf338615ae5bbe4674deef`, 2026-12-09 06:26:49 UTC, success; job 148097155722 ran 42 seconds.
* Both logs, lines 241-245, report matching declared/computed denominators: `kyt_breakout 4/4 OK`, `z_fade 5/5 OK`, and `prereg OK: 8 test(s)`. Lines 257-258 show nine pytest tests passed, not eight; eight is the registry count.
* [48266578450](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266578450), push to `fix/ml-retrain-requirements-pin`, failed on 2026-12-09 09:01:58 UTC: lines 241-245 show an unresolved conflict marker in `tools/hub_prereg_forward.py`, a SyntaxError and exit 1. This was a non-main branch, not evidence that main failed.

## Findings and recommended actions

1. [Workflow lines 29-32](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3b9b3278fc1a61c8773ee88a30c5c277b8f23f4c/.github/workflows/prereg-denominator-guard.yml#L29-L32) use a single group across all branches and events, with `cancel-in-progress: false`, and say each edit is queued. [GitHub's concurrency documentation](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency) says the default allows only one pending run; a new pending run replaces the previous pending run. Under overlapping changes, unrelated branches can thus cancel each other's pending checks. Scope the group per ref and/or use `queue: max` if serial execution is actually needed; `queue: max` has a 100-pending limit and does not guarantee unlimited delivery. Validate overlapping PR and push runs.
2. The [path filters](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3b9b3278fc1a61c8773ee88a30c5c277b8f23f4c/.github/workflows/prereg-denominator-guard.yml#L12-L24) omit imported helpers, including `tools/prereg_bar.py` and `tools/trade_unit.py` ([imports](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3b9b3278fc1a61c8773ee88a30c5c277b8f23f4c/tools/hub_prereg_forward.py#L45-L52)). A PR changing only these helpers will not trigger this specific guard; determine the relevant dependency set and add paths or use an appropriately scoped broader trigger. Do not infer that other CI does not cover them.
3. On the latest run checkout took 28 seconds and pip installation 10 seconds, versus roughly 3 seconds for the checks. The workflow installs unpinned packages and does not configure pip caching. Consider measured checkout optimization and dependency pinning/cache keyed to a dependency file; first confirm the job's actual needs and avoid asserting savings without measurement.

No source or workflow changes were made. Previous review was `REVIEW-mausbot-eltonsdesktop-20261209T211140Z.md`; this follow-up adds the latest main/branch evidence and trigger/concurrency analysis rather than treating its green verdict as sufficient.
