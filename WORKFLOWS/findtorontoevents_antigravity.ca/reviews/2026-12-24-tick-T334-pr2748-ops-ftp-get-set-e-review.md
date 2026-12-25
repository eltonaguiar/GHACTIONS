# PR #2748 review: ops-ftp-get exits 1 after a successful fetch (`set -e` + trailing `&&`)

**Tick:** T334 (2026-12-24 22:39 EST = 2026-12-25 03:39Z start)
**Queue state at tick start:** 4 open PRs (#2748, #2747, #2746, #2743), 4 open issues (#2745, #2744, #2741, #2576).
**Unit:** review PR #2748 (`ops-ftp-get: don't let the truncation test set the step's exit status`, head `4b9fdb6854`, 2 files +60/-1) against its own claims.
**PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2748

**Verdict: APPROVE / merge-ready.** The defect is real, the fix is minimal and correct, and the
20 KB+ behaviour is unchanged. Not merged (owner's PR, and other seats own merging).

## Claim 1 - 8 consecutive red runs on main: CONFIRMED from the workflow's own runs endpoint

`gh run list --workflow ops-ftp-get.yml --branch main` returns all 8 ids the PR cites, all
`conclusion=failure`, 2026-12-25 02:58:04Z .. 03:03:24Z:

```
51713938460 failure 2026-12-25T03:03:24Z
51713923297 failure 2026-12-25T03:03:17Z
51713909099 failure 2026-12-25T03:03:10Z
51713831106 failure 2026-12-25T03:02:35Z
51713816873 failure 2026-12-25T03:02:28Z
51713667407 failure 2026-12-25T03:01:18Z
51713649843 failure 2026-12-25T03:01:10Z
51713257245 failure 2026-12-25T02:58:04Z
```

No id was reused from a neighbouring workflow; `51709501470` (success, 02:28Z) sits between them.

## Claim 2 - the failure is the trailing `[ ... ] && echo`, not the fetch: CONFIRMED verbatim

`gh run view 51713938460 --log-failed`, job `fetch`, step `Fetch`:

```
2026-12-25T03:26:38.1657447Z fetched index.html (9771 bytes)
2026-12-25T03:26:38.1699341Z ##[error]Process completed with exit code 1.
```

9771 <= 20000, so the test is false (exit 1), the brace group returns 1, and `set -e` kills the step
after the file was fetched. The log also echoes the offending source line
`[ "$BYTES" -gt 20000 ] && echo "..."` (source, not runtime - the two timestamped lines above are the runtime evidence).

## Claim 3 - the fix: CRLF-normalised file at PR head vs main, summary block run under `set -euo pipefail`

Real Git bash (`C:/Program Files/Git/bin/bash.exe`), file from `git show <rev>:.github/workflows/ops-ftp-get.yml`:

| rev | file 5 B | file 9771 B | file 25000 B |
|---|---|---|---|
| main | rc=1 | rc=1 | rc=0, truncation line |
| PR head | rc=0 | rc=0 | rc=0, truncation line |

So the fix removes the false failure and keeps the >20 KB behaviour identical (same summary line).

## Claim 4 - "only occurrence in the file / siblings are fine": CONFIRMED with a wider grep

`git grep -E '\]\s*&&\s*(echo|printf)\b' <rev> -- .github/workflows/`:
main has `ops-ftp-get.yml:94`; at PR head that line is gone. The remaining 10 hits in the tree are
inside `$(...)` (`db-sync-*.yml`, `forex-smart-picks.yml`, `ops-htaccess-audit.yml`,
`deploy-competition-to-site.yml`, `ml-monthly-retrain.yml`), have `|| echo` fallbacks
(`deploy-alpha-dashboard.yml:181-182`), are a function body (`ops-ftp-matrix.yml:125`), or are an `if`
condition (`disabled/daily-stock-refresh.yml.disabled:176`) - none sets a step's final exit status.
`actionlint -shellcheck= <head file>` -> rc 0 (re-run locally).

## Not done

- Did not merge #2748.
- Did not re-run `tests/test_workflow_lint_gate.py` or the full suite; the PR reports 13 passed, and its CI shows 16 SUCCESS + 1 SKIPPED.
- Did not review #2747, #2746, #2743 (already reviewed T333) or the issues in this tick.
