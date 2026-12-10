# Battleground mass backtest: follow-up review, 2026-12-10

Review only; no workflow fix or run was made. This supplements the
[prior persistence review](https://github.com/eltonaguiar/GHACTIONS/blob/main/eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/battleground-mass-backtest/reviews/REVIEW-EVIDENCE-2026-12-09T1930Z.md).

## Status and metadata

At approximately 05:00 UTC, GitHub reported workflow 283086384 as
`disabled_manually`; it is dispatch-only, not an active scheduled job. The
tracker's `ACTIVE_WORK` label is therefore not the live GitHub state.
The latest run remains [45782875832](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45782875832):
dispatch on 2026-11-26, commit `d0cc614aed25afc57ab411923d7f375bcf87223f`,
08:24:21–08:53:28 UTC, success, job 139782356469. Its artifact API
currently returns zero artifacts. Current main inspected at
`af27e467e31f6dcdbf1cc274c332ff2d5aef43d1`; the current definition has not
been exercised by a newer run.

## Evidence and verdict

**Historical false success, already identified; unresolved if re-enabled.**
The following are sanitized excerpts with line numbers from
`gh run view 45782875832 --log`, not from the echoed shell script:

```text
3120  Total: 869 strategies in 28.1 min
3121  Passed: 130 (15%)
3122  Failed: 410
3123  Errors: 329
3124  Results: .../incubator/backtest_results/real_data_sweep_20261126_085323.json
3126  Created 564 .meta.json files for dashboard discovery
3754  nothing added to commit but untracked files present (use "git add" to track)
3755  No changes to commit
```

The historical workflow's
[staging and commit step](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/d0cc614aed25afc57ab411923d7f375bcf87223f/.github/workflows/battleground-mass-backtest.yml#L101-L111)
suppressed staging errors and treated a failed commit as success. The current
[ignore rule](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/af27e467e31f6dcdbf1cc274c332ff2d5aef43d1/.gitignore#L426-L430)
excludes the generated sweep JSON; that specific result was absent from main
when checked. The historical workflow did not upload an artifact. This proves
that the green result did not establish durable retention of that sweep, not
that every other side effect failed.

Current main adds `yfinance` to installation and adds a
[missing-output / >50% error gate](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/af27e467e31f6dcdbf1cc274c332ff2d5aef43d1/.github/workflows/battleground-mass-backtest.yml#L180-L200).
These changes were not present in the historical run. The historical 329/869
errors are about 37.9%, below that current threshold; an equivalent error rate
would produce a warning, not a gate failure. The gate runs **after** the
[commit/push step](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/af27e467e31f6dcdbf1cc274c332ff2d5aef43d1/.github/workflows/battleground-mass-backtest.yml#L101-L146),
so it cannot prevent publishing results before a gate failure.

## Actionable follow-up

Before any re-enable, explicitly decide the retention destination, verify
output is persisted there, and fail on staging/push errors instead of masking
them. Run the quality gate before publishing; agree on an acceptable error
threshold and investigate import and strategy-interface errors. Verify a new
dispatch against the resulting revision and its retained output. Do not infer
current behavior solely from this old run.
