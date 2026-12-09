# Review stub - gha-failure-digest.yml (SUSPECT)

**State:** RECOVERED - latest scheduled run is green. Historical `failed_step`/`rate_limited` patterns predate the current per-repo `github.token` + 1000-run scan window design and are addressed in the YAML.

## Trigger / schedule
- `on`: schedule cron `'37 */2 * * *'` (every 2h at :37) + `workflow_dispatch` (input `limit`, default 1000).

## YAML facts
- Concurrency: `group: ${{ github.workflow }}`, `cancel-in-progress: false`.
- `timeout-minutes: 20`.
- Permissions: `actions: read`, `contents: read`, `issues: write` (digest issue).
- No setup-python cache; checkout `fetch-depth: 1`.
- Sweep step uses `GH_TOKEN: ${{ github.token }}` (own 1000/hr per-repo bucket) to avoid emptying the shared account PAT bucket; issue post/close uses `secrets.GH_PAT || github.token`, `continue-on-error: true` with a `::warning` trap (Q7-compliant, not a silent mask).

## Cost / reliability (ledger)
- 99 runs (sweep), 124 total min, ~1.3 min avg; historical `failed_step:36`, `rate_limited:6`.
- Reported fail_pct ~0% (latest all green).

## Evidence - current status
- Latest schedule run `48215242499` `success` 2026-12-09T02:42:36Z.
- Evidence in cached triage: historical run `45890928038` failed `missing_file` - `python3: can't open file tools/gha_raw_logs.py: No such file or directory` at step "Sweep latest run per workflow and fetch failing raw logs" (the tool did not exist yet on that SHA). This is a code-availability gap, not infra.

## Root cause / disposition
- The `failed_step` cluster is the sweep step failing when `tools/gha_raw_logs.py` was absent on the checked-out SHA; the `rate_limited` cluster is the sweep sharing the account PAT 5000/hr bucket (mitigated by switching the sweep to `github.token` per the YAML comment).
- This is a REPORTER by design (exits 0 even when the fleet is red; reports via issue + artifact). It should not be treated as a gate.
- **Disposition: KEEP.** Current schedule is green. Re-check if the sweep starts rate-limiting again on the per-repo bucket, or if `tools/gha_raw_logs.py` is ever dropped from `main`.
