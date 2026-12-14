# badge-only T192 - `statistical_validation`

- run: [49188246811](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49188246811)
- event: schedule created `2026-12-14T00:55:49Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T00:58:09.9907598Z   Validated: False`
- supporting: `2026-12-14T00:58:09.9904541Z Strategy WITH edge:`
- supporting: `2026-12-14T00:58:09.9905010Z   Sample size: 500`
- supporting: `2026-12-14T00:58:10.1114945Z fatal: pathspec 'statistical_validation.log' did not match any files`
- supporting: `2026-12-14T00:58:10.4843637Z Nothing to push — local HEAD matches origin/main`
- note: SILENT_FAILURE — issue #2326. Cron `23 0 * * *`, 210 runs. `python statistical_validator.py` only runs its `__main__` self-test on np.random.seed(42) fixtures (500 samples, both arms `Validated: False`, Sharpe 0.516 vs 0.517, PSR 1.000); it never loads a signal file or DB row. The report step is a single-quoted heredoc so STATISTICAL_VALIDATION_REPORT.md on main literally begins `# Statistical Validation Report - $(date -u '+%Y-%m-%d %H:%M UTC')` and has not changed since 2026-05-23 (commit 34463f11). Commit step: `fatal: pathspec 'statistical_validation.log' did not match any files`, then `Nothing to push — local HEAD matches origin/main`. Same Validated: False + Nothing to push in 49048301748 and 48908798997.
- run id resolved from this workflow's own `statistical_validation.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:46 EST
