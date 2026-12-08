# bond-agent.yml

Workflow file: `.github/workflows/bond-agent.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48077264176 | schedule | completed | success | 2026-12-08T14:05:06Z |
| 47837726528 | schedule | completed | success | 2026-12-07T14:05:21Z |

## Findings

- [high] module_not_found: 2026-12-08T14:06:02.5407703Z sys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd***relative

_reviewed snapshot 2026-12-08_