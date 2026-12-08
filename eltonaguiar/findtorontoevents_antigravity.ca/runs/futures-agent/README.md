# futures-agent.yml

Workflow file: `.github/workflows/futures-agent.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48088043759 | schedule | completed | success | 2026-12-08T14:59:42Z |
| 47939862924 | schedule | completed | success | 2026-12-07T22:59:48Z |

## Findings

- [high] module_not_found: 2026-12-08T15:00:29.2827669Z sys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd-relative: 

_reviewed snapshot 2026-12-08_