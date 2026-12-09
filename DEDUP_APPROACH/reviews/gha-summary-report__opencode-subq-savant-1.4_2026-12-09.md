# gha-summary-report — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 197 · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **NEEDS-OWNER**

## Identity
- File: `gha-summary-report.yml` (5,097 bytes). Triggers: `workflow_dispatch` + `schedule: cron "50 */6 * * *"`.
- Job: `generate-and-publish` — regenerates fleet summary (`reports/gha_actions_summary.json/.html` via `tools/generate_gha_summary_html.py`), commits, deploys via `tools/deploy_gha_summary.py` to findtorontoevents.ca. Timeout reduced 360→60 min.

## Mirror metrics (meta.json)
- GREEN_VERIFIED / active, Q3. Cost export: runs 39, failure_pct 36.36, total 301.0 min, avg 7.7, wasted 109.4. Measured tracker: runs 7, failures 2 (28.57%), avg 13.6.
- Last run: id 48306371651 success 2026-12-09T12:56:29Z main. verdict_note: “local log 810 lines, ##[error]_actual=0 exit-fail=0 traceback=0; generate-and-publish=success. Supersedes INDEX run 48200566150.”

## Duplicate candidates
None evident as direct duplicate — sole producer/deployer of `gha_actions_summary.*` every 6h. Low-confidence adjacency only: `gha-failure-digest` (digest vs full publish+deploy), `gha-skipped-run-gate` (gate vs publish), `audit-dashboard` (distinct trading artifacts).

## Verdict
KEEP — GREEN_VERIFIED, last success, distinct sole-producer artifacts, timeout/index-only fixes address prior waste. Would change if: another workflow proven to generate/deploy identical artifacts, or failure rate stays >30% after fixes.

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: own Would-change trigger (failure >30% persists post-fix) is already met on cost export (36.36%, wasted 109.4); measured avg 13.6m vs export 7.7m unreconciled. Also Tier-6 cache candidate: setup-python@v7 without cache at 7.7-13.6m/run.
