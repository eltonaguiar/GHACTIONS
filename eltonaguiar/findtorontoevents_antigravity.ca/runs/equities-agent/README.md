# equities-agent.yml

Workflow file: `.github/workflows/equities-agent.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48163557291 | schedule | completed | success | 2026-12-08T21:17:50Z |
| 48068507561 | schedule | completed | success | 2026-12-08T13:17:17Z |

## Findings

- [high] module_not_found: 2026-12-08T13:17:57.5692309Z sys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd-relative: 
- [high] module_not_found: 2026-12-08T21:19:15.7209232Z sys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd-relative: 

_reviewed snapshot 2026-12-08_