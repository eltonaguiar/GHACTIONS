# Review stub - gha-summary-report.yml (SUSPECT)

**State:** RECOVERED - latest schedule run green, but note the very high `timeout-minutes: 360` and a 36.36% historical failure rate from `timeout` (11). The commit-displacement class is addressed by the index-only `safe_commit_push.sh`.

## Trigger / schedule
- `on`: schedule cron `"50 */6 * * *"` (every 6h) + `workflow_dispatch`.

## YAML facts
- `run-name: "${{ github.workflow }} · ${{ github.event_name }} · ${{ github.sha }}"`.
- Concurrency: `group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`.
- `timeout-minutes: 360` (6h - the largest timeout in the reviewed set).
- Permissions: `contents: write`, `actions: read` (fleet summary needs run lists).
- Checkout `fetch-depth: 1`; setup-python 3.11; `gh auth status` step; generate summary (`generate_gha_summary_html.py --max-workers 8 --log-timeout 120`); commit via `safe_commit_push.sh` with `SAFE_COMMIT_INDEX_ONLY=1`, `MAX_TOTAL_SECONDS=1500`, `GIT_PULL_TIMEOUT=180`; verify push via re-read of origin/main; FTP deploy to findtorontoevents.ca.

## Cost / reliability (ledger)
- 39 runs, 301 total min, ~7.7 min avg; `fail_pct: 36.36`. Historical `timeout:11`. Two failing schedule runs captured: `48135287854`, `48005883283` (2026-12-08).

## Evidence - current status
- Latest schedule run `48200566150` `success` 2026-12-09T00:57:02Z.
- Failing run `48135287854` (2026-12-08T18:51:59Z) corresponds to the YAML's own note: "Rebase failed or timed out → rejected (fetch first) x3" - commit made but never pushed, budget exhausted (the index-only mode was added on 2026-12-08 to fix this).

## Root cause / disposition
- `timeout:11`: the commit step's rebase/merge loop (pull timeout 180s × rebase+merge per attempt) exhausting the 1500s budget before the report could be pushed - the exact "commit made but never pushed" data-loss class. Mitigated by `SAFE_COMMIT_INDEX_ONLY=1` (index-only) which fetches the tip, builds the commit on a private index and pushes - seconds per attempt.
- The 360-min job timeout is very large; if the fleet summary generation is slow, that is the reason, but it also means a hung run occupies a runner for up to 6h.
- **Disposition: KEEP.** Green. Watch the index-only commit fix on the next high-traffic main window to confirm it eliminates the stale-base rejection. If the fleet summary generation is the bottleneck, consider `--max-workers` tuning before relying on the 360-min cap.
