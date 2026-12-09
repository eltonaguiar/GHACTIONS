# equities-agent - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x3, http_401_403 x2

## Run under review

- run id: `48163557291`  conclusion: `success`  duration: `99.0s`  branch: `cb5f318baa35`
- workflow file: `.github/workflows/equities-agent.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 3 |
| http_401_403 | 2 |

### module_not_found
    2026-12-04T21:18:21.8200863Z [36;1msys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd-relative: a relative resolve() silently ins
    2026-12-08T13:17:57.5692309Z [36;1msys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd-relative: a relative resolve() silently ins

### http_401_403
    2026-12-08T13:18:04.5147855Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID B05
    2026-12-08T21:19:22.1557028Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID F32

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 6 (1626 lines) from `runs/equities-agent/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
