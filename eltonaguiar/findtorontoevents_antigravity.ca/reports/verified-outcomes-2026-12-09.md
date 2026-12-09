# Verified outcomes - 2026-12-09

Three fixes were checked against the runs that followed them, not against the merge commit. One of them was a
regression this review introduced, which is the argument for doing this step at all.

## 1. Protected Path Guard - fix holds

`#1726` was merged because the guard crashed on every pull request. After the merge:

```
6 completed runs, 6 success
events include pull_request on 4 different branches
the previously-red 'guard' job now concludes success
```

Status: **verified**. This is the case that mattered - the guard runs on PR events, so a green push run alone
would not have proven it.

## 2. PYTHONPATH repo-root - landed, then broke a workflow


`#1728` added `env: PYTHONPATH: ${{ github.workspace }}` to two workflows. `ci-tests.yml` was fine.

`now-scanner.yml` **already had a top-level `env:`** carrying `AUDIT_DB_PASS`, and the generator tested only for
the string `PYTHONPATH`, not for an existing env block. Two `env:` keys in one document is invalid to GitHub:

```
48225014962  4097f5d  failure  jobs=[]  log not found
48224984128  4097f5d  failure  jobs=[]
48223070538  078b41c  success            <- last good, before the merge
```

**Fingerprint:** `conclusion=failure` + `jobs=[]` + `log not found` means the workflow FILE is invalid. A failing
step always produces a job and a log; there is no log to read.

`#1729` collapsed the two blocks into one. Confirmed by dispatching the workflow: run `48225599910` produced a
real `scan` job. Then a push on a divergent branch (`8f53322d`, never merged) failed again with `jobs: []` -
correctly, because that branch still carried the pre-fix file. Checked main directly: `env` appears once and
`e46b84cb` is in main's history.

Status: **verified on main**; red runs on old branches are expected until they rebase.

## 3. Local validation is not enough


`actionlint` caught exactly this defect, which PyYAML did not:

```
.github/workflows/now-scanner.yml:18:1: key "env" is duplicated in workflow. previously defined at line:8,col:1
[syntax-check]
```

`yaml.safe_load` silently keeps the last duplicate, so a local parse-OK check proves nothing about whether
GitHub will load the file. Either run actionlint before pushing a workflow edit, or assert two things in code:
no duplicate top-level key in the raw text, and `jobs` parses as a populated dict.

## Method note

All three checks used the run list plus the run's job list, never the merge badge. A merged PR only proves the
change is in history; it says nothing about whether the workflow still loads or whether the job it was meant to
fix now passes.

