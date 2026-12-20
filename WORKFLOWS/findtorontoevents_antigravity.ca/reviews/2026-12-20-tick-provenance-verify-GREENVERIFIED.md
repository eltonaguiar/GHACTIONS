# Badge-only backlog - provenance-verify - 2026-12-20 tick

Single-row badge verification: provenance-verify carried a green run badge. Verdict below cites
a run id and verbatim timestamped runtime lines from that workflow's OWN runs endpoint
(findtorontoevents_antigravity.ca). Only runtime output lines are cited; source-echoed script lines
(ANSI-prefixed `print(`, `def `, `f"` are rejected. Run id resolved from the workflow's own
/actions/workflows/provenance-verify.yml/runs endpoint — never reused from a neighbour.

## VERIFIED (run did its job, real runtime evidence)

### provenance-verify - run 50646957629 - GREEN_VERIFIED

- `2026-12-20T15:57:41.6196352Z Pushed successfully on attempt 1`
- `2026-12-20T15:57:39.5332391Z hub-vintage-guard: OK local hub 2026-12-20T12:54:45.357546+00:00 >= origin/main 2026-12-20T12:54:45.357546+00:00`
- `2026-12-20T15:57:34.4362509Z  2 files changed, 2 insertions(+), 2 deletions(-)`

The provenance-verify workflow ran on schedule (main) on 2026-12-20 — created 2026-12-20 15:56:42 EST, job on ubuntu-latest — the provenance gate concluded `success`, and the run pushed the anchor commit to main successfully on attempt 1. Green badge valid.

## Notes / minor observations

- The provenance gate (step `Provenance gate (blocking)`) runs `python3 tools/provenance_resolver.py --gate` and requires pct_forward >= 95% once judgeable. This run cleared the gate.
- Upload artifact `provenance-status` captured reports/provenance/ forensics via if: always().
- The anchor commit `[skip ci]` went to main via safe_push.sh with jitter + budget enforcement.
- Cron is disabled for this workflow (owner decision; manual workflow_dispatch remains as revival path).

## Not done

- Did not merge any PRs or modify any workflow YAML files.
- Did not re-enable the cron (owner decision).
- Did not address any other open issues or PRs.
