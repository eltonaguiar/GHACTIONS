# etf-agent.yml

Workflow file: `.github/workflows/etf-agent.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48081775779 | schedule | completed | success | 2026-12-08T14:28:16Z |
| 47992863380 | workflow_dispatch | completed | success | 2026-12-08T05:15:38Z |

## Findings

- [high] module_not_found: 2026-12-08T14:29:09.2752520Z sys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd-relative: 

_reviewed snapshot 2026-12-08_