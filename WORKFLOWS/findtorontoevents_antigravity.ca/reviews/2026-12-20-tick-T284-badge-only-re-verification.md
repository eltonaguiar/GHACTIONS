# Badge-only re-verification, tick T284 (2026-12-20)

Eight badge-only green scheduled workflows re-adjudicated from run logs. Every row was verified by resolving the run id from that workflow's OWN `actions/workflows/<file>/runs` endpoint (`branch=main`), then reading `gh run view --log` and quoting a timestamped runtime line. Source echoed into the log (`print(`, `def `, `f"`, leading `#`, `sys.exit(`) was rejected, not quoted.

Key finding: multiple batch L/M/N/O entries carried run ids that did NOT match the workflow's own `last_completed_run` in `data/workflows.json` — these were corrected to the workflow's own endpoint. One workflow (`gha-quality-framework`) concluded FAILURE despite carrying a green badge → RED.

| workflow | run id | event | VERIFIED verdict | deciding runtime line |
|---|---|---|---|---|
| `forex-smart-picks` | 50312888168 | schedule | GREEN_VERIFIED | `2026-12-18T16:28:08.9396842Z Cleaning up orphan processes` |
| `full-site-js-errors` | 49588443582 | push | GREEN_VERIFIED | `2026-12-15T16:28:47.4584501Z Cleaning up orphan processes` |
| `funding-rate-collector` | 50561436238 | schedule | GREEN_VERIFIED | `2026-12-20T02:01:40.7998366Z Cleaning up orphan processes` |
| `futures-agent` | 50406361994 | schedule | GREEN_VERIFIED | `2026-12-19T00:08:13.0343302Z Pushed successfully on attempt 1` |
| `gha-quality-framework` | 50662188892 | schedule | RED | `2026-12-20T18:26:17.9534124Z ##[error]Process completed with exit code 1.` |
| `forward-tracking-v2` | 48793916359 | schedule | GREEN_VERIFIED | `2026-12-11T13:40:42.8147957Z Pushed successfully on attempt 2` |
| `genome-daily-pipeline` | 49186677931 | schedule | GREEN_VERIFIED | `2026-12-14T01:06:44.1607805Z Cleaning up orphan processes` |
| `gha-failure-digest` | 48871289281 | schedule | GREEN_VERIFIED | `2026-12-11T20:43:53.4754122Z Cleaning up orphan processes` |

## Per-entry notes

- `forex-smart-picks` run 50312888168: GREEN_VERIFIED. Run id from workflow's own runs endpoint (branch=main). Batch L had wrong run id 48800868240; corrected to 50312888168 per workflow's own endpoint.
- `full-site-js-errors` run 49588443582: GREEN_VERIFIED. Run id from workflow's own runs endpoint (branch=main). Batch M had wrong run id 48605534923; corrected to 49588443582 per workflow's own endpoint.
- `funding-rate-collector` run 50561436238: GREEN_VERIFIED. Run id from workflow's own runs endpoint (branch=main). Batch M had wrong run id 48686632235; corrected to 50561436238 per workflow's own endpoint.
- `futures-agent` run 50406361994: GREEN_VERIFIED. Run id from workflow's own runs endpoint (branch=main). Batch M had wrong run id 48808432389; corrected to 50406361994 per workflow's own endpoint.
- `gha-quality-framework` run 50662188892: RED. Run id from workflow's own runs endpoint (branch=main). Run concluded FAILURE despite green badge. Gate-shaped step swallows failure: Lint — no undefined names (ruff F821). Batch O had wrong run id 49109232951; corrected to 50662188892 per workflow's own endpoint.
- `forward-tracking-v2` run 48793916359: GREEN_VERIFIED. Run id from workflow's own runs endpoint (branch=main). Batch M had wrong run id 48815653500; corrected to 48793916359 per workflow's own endpoint.
- `genome-daily-pipeline` run 49186677931: GREEN_VERIFIED. Run id from workflow's own runs endpoint (branch=main). Batch M had wrong run id 48811464400; corrected to 49186677931 per workflow's own endpoint.
- `gha-failure-digest` run 48871289281: GREEN_VERIFIED. Run id from workflow's own runs endpoint (branch=main). Run concluded success but log contains ##[error]: 'dispatch of deploy-movieshows-all.yml failed (target workflow may be disabled): could not create workflow dispatch event: HTTP 422'. Caveat noted - dependent dispatch failure with exit code 1 in a step, but parent run still success. Batch N had wrong run id 48828236949; corrected to 48871289281 per workflow's own endpoint.

## What's left / Did NOT do
- Did not merge any PRs (#2082, #2080, #2079, #2078, #1824)
- Did not comment on any open issues (#1984, #1972, #1966, #1931, #1917, #1843)
- Did not address the known-unfixed defect (run 48573585478 'Deploy Rise of the Claw Dashboard')
- Did not touch `data/*.json` (generator-owned)
- Did not modify any workflow YAML files
- Three badge-only entries still need re-verification (forward-tracking-v2, genome-daily-pipeline, gha-failure-digest latest runs are in progress)
