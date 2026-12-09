# Review — audit-hourly-update.yml (CONDITION)

- **Flagged:** CONDITION — 192 runs, timeout:16, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 97 success / 3 failure
- Failures: 48266242581 (push on `fix/ml-retrain-requirements-pin`, 0 jobs — artifact),
  47499002104 and 47493829713 (schedule, 2026-12-05)
- Job 145608527695 (run 47499002104, 2026-12-05) failed at **checkout**:
  `fatal: could not read Username for 'https://github.com': terminal prompts disabled`
  — repeated twice with the 17s retry, then failed. This is a transient GitHub-side
  auth/credential incident, not a config bug.

## Signature
- The Dec-5 checkout-auth failure is **systemic**: the identical `could not read Username` error hit
  audit-hourly-update, conviction-picks, darwin-evolution, mega-mutation-tracker, skyrocket-detector
  and quick-guess-ml in the same ~06:50–09:17 UTC window. Resolved by the platform; no recurrence in
  subsequent runs.

## YAML facts
- `on.schedule`: `19 * * * *` + workflow_dispatch
- `permissions: contents: write`; concurrency group `auto-commit-main-audit-hourly-update`,
  `cancel-in-progress: false`
- `timeout-minutes: 10`; checkout with `token: ${{ secrets.GH_PAT || github.token }}`
- Run `generate_hourly_update.py` under `timeout 300` (5-min script guard), then commit via
  `safe_push.sh`

## Classification: **RECOVERED**
The only recent failures are (a) a Dec-5 transient checkout-auth incident shared across many
workflows and (b) a push-branch artifact. No active timeout/auth issue; subsequent runs green.

## Recommended hardening
- No code change required for the Dec-5 incident (platform-side).
- Monitor `GH_PAT` validity; checkout already falls back to `github.token`, which is sufficient.
