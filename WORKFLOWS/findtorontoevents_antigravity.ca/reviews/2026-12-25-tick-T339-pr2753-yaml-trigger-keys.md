# PR #2753 review - REQUEST CHANGES (YAML round-trip destroyed the `on:` trigger key)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2753 "fix: move lftp-based FTP/ops workflows off gx10 to ubuntu-latest" (author eltonaguiar, not draft)
- Head: 057bd85cfdab2f7b22d097d919482a861f8835ae, base: f3ec315b7bf33870167e81e85e04fea6065a2f5b, MERGEABLE / UNSTABLE
- Diff: 5 files, +371 -577 (.github/workflows/deploy-fte-index.yml, docroot-retire.yml, ops-htaccess-audit.yml, tests/test_ftp_deploys_on_hosted_runners.py, updates/2026-12-25-move-lftp-workflows-to-ubuntu-latest.md)
- CI at review time (head sha): actionlint x2 FAILURE; everything else SUCCESS (test 3.12 shards 1-3, coverage ratchet gating, schedule guards, secret scans, interpreter sentinel); Gitleaks tree scan SKIPPED (expected on PR diffs)
- Verdict: REQUEST CHANGES. The stated goal (runs-on: ubuntu-latest) is correctly implemented, but all three rewritten workflows lost their trigger key.

## Blocking defect: `on:` became `true:`

Each edited workflow was evidently re-serialized through a YAML 1.1 loader/dumper (PyYAML `safe_load` + `dump`), where the bare key `on` parses as boolean `True` and is written back as `true:`. GitHub Actions requires the key to be `on`.

Evidence - run 51737860384, job 159941629048 ("actionlint (structural errors only)"), verbatim runtime log lines:

```
2026-12-25T06:15:25.8888603Z actionlint: 1.7.7
2026-12-25T06:15:25.8889051Z workflow files matched: 434 (minimum 300)
2026-12-25T06:15:25.9628703Z .github/workflows/deploy-fte-index.yml:1:1: "on" section is missing in workflow [syntax-check]
2026-12-25T06:15:25.9636695Z .github/workflows/deploy-fte-index.yml:2:1: unexpected key "true" for "workflow" section. expected one of "concurrency", "defaults", "env", "jobs", "name", "on", "permissions", "run-name" [syntax-check]
2026-12-25T06:15:25.9638855Z .github/workflows/docroot-retire.yml:1:1: "on" section is missing in workflow [syntax-check]
2026-12-25T06:15:25.9640803Z .github/workflows/docroot-retire.yml:2:1: unexpected key "true" for "workflow" section. expected one of "concurrency", "defaults", "env", "jobs", "name", "on", "permissions", "run-name" [syntax-check]
2026-12-25T06:15:25.9642343Z .github/workflows/docroot-retire.yml:72:11: property "confirm" is not defined in object type {} [expression]
2026-12-25T06:15:25.9643671Z .github/workflows/docroot-retire.yml:130:11: property "confirm" is not defined in object type {} [expression]
2026-12-25T06:15:25.9644926Z .github/workflows/ops-htaccess-audit.yml:1:1: "on" section is missing in workflow [syntax-check]
2026-12-25T06:15:25.9646351Z .github/workflows/ops-htaccess-audit.yml:2:1: unexpected key "true" for "workflow" section. expected one of "concurrency", "defaults", "env", "jobs", "name", "on", "permissions", "run-name" [syntax-check]
2026-12-25T06:15:25.9657132Z ##[error]Process completed with exit code 1.
```

The second actionlint check (run 51737826616, job 159941517514, 2026-12-25T06:14:57Z) reports the same set of errors.

Independently re-derived (not taken from the PR description or CI alone): fetched the file contents at base and head via the contents API and parsed them with PyYAML 6.0.4 `safe_load`:
- docroot-retire.yml at base: top-level keys include 'on'; at head: `['name', True, 'permissions', 'concurrency', 'env', 'jobs']` - `'on' in doc` is False, `True in doc` is True.
- deploy-fte-index.yml at base: `on:` with workflow_dispatch / push / workflow_run; at head: `true:` holding those same triggers, i.e. `push` and `workflow_dispatch` now hang off a key that is not `on`.
- ops-htaccess-audit.yml: base `on: workflow_dispatch:`; head `true: workflow_dispatch: null`.

Consequence: the three workflows this PR is about declare no recognisable trigger. Worst case they never run at all (silent - the deploy stops happening and nobody gets an error); best case GitHub coerces the key and the PR still cannot merge with the actionlint gate red. Either way it is not mergeable as-is.

## Why the test shards stayed green

`tests/test_ftp_deploys_on_hosted_runners.py` only asserts `jobs.*.runs-on == 'ubuntu-latest'` via `yaml.safe_load(...).get('jobs')`. It never asserts that the workflow has an `on:` trigger, so a workflow with zero triggers passes it. Suggested guard (same file, cheap): for each name in MOVED, `assert 'on' in yaml.safe_load(path.read_text())` - or better, assert the raw key is the string `on` by composing nodes, since a YAML 1.1 load reports it as `True`.

## Non-blocking

- The rewrite also dropped the explanatory comment blocks (docroot-retire.yml 13,605 -> 10,725 bytes; deploy-fte-index.yml 10,704 -> 9,449 bytes), including the ownership headers ("Ownership: omp (kanban Home-77)", "Ownership: hermes-desktop"). Worth restoring - that context is the reason those files are dispatch-only.
- `workflow_dispatch: null` on deploy-fte-index.yml / ops-htaccess-audit.yml is equivalent to the base's empty `workflow_dispatch:` (no inputs existed at base) - not a defect in itself.
- runs-on is correctly `ubuntu-latest` in all three files at head (L26 / L20 / L8), so the intended fix is right; the file rewrite is what broke it.

## What is needed to merge

Re-key `true:` back to `on:` in the three workflows (and re-add the comments), add the trigger assertion to the test, then re-run actionlint.
