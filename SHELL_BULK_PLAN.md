# Bulk `shell: bash` + `set -euo pipefail` remediation plan (origin/main) - 2026-12-09

Scanned 445 workflows live on `origin/main` via `git show` (script: `diag/shell_bulk_scan.py`; machine list: `data/shell-bulk-2026-12-09.json`). Missing `shell: bash` anywhere in file: **421**.

## Buckets (heuristic, stated per file in the JSON)

- `SAFE_TO_BULK_ADD` — no `shell: bash`, has run steps, no bashisms (`[[`, arrays, `declare -A`, process substitution, shell functions, `source`, `coproc`), and fewer than 2 `|| true` swallows. Adding `shell: bash` and prepending `set -euo pipefail` to run blocks should be behavior-preserving.
- `NEEDS_REVIEW` — missing shell but bashisms present or >=2 `|| true` swallows: `set -euo pipefail` can change semantics (a deliberately tolerated failure becomes fatal). Add `shell: bash` only after per-file review; treat `set -e` separately.
- `NOT_NEEDED_*` — no run steps at all, or every run is a single-line bare `python ...` with no shell metacharacters (`| & ; $ ( )`). Shell declaration is irrelevant there; skip.
- `ALREADY_SHELL_BASH` — already declares `shell: bash` somewhere; untouched.

| bucket | count |
|---|---|
| `ALREADY_SHELL_BASH` | 24 |
| `NEEDS_REVIEW` | 135 |
| `NOT_NEEDED_NO_RUN_STEPS` | 4 |
| `NOT_NEEDED_SINGLE_LINE_PYTHON` | 7 |
| `SAFE_TO_BULK_ADD` | 275 |

Totals: SAFE=275, REVIEW=135, NOT_NEEDED=11, already-shell=24; missing-shell total = 421.

## Representative evidence (file:line)

- `.github/workflows/2hour_challenge.yml` (first `run:` at line 46; bucket=NEEDS_REVIEW; bashisms=False; swallow_true=3)
- `.github/workflows/ai-leaderboard-freshness.yml` (first `run:` at line 49; bucket=SAFE_TO_BULK_ADD; bashisms=False; swallow_true=0)
- `.github/workflows/anti-overfit-gate.yml` (first `run:` at line 81; bucket=SAFE_TO_BULK_ADD; bashisms=False; swallow_true=0)

## Transformation rule

1. Prefer **job-level** defaults when every `run:` step in the job is bash-compatible:

```yaml
jobs:
  <job>:
    defaults:
      run:
        shell: bash
```

2. Otherwise add **step-level** `shell: bash` to each multi-line `run:` step.
3. `set -euo pipefail`: insert as the first line of each multi-line run block (SAFE bucket only). Never prepend to a block whose first line is a heredoc opener (`python3 - <<'EOF'`) — there the shell is already the interpreter's stdin host and `set -e` belongs before the heredoc command, reviewed per file.
4. Never add to steps using another shell explicitly (`shell: python`, `pwsh`, `cmd`).

## Safe execution order (not a blind mass commit)

1. Generate a patch per file (scripted), `yaml.safe_load` every touched file, and require a clean diff review of the canary set below.
2. Canary first (<=10 files: 5 SAFE smallest-scope + up to 5 REVIEW), merged to a branch, `workflow_dispatch` each canary on that branch, compare step outcomes/logs against the same workflow on `main`.
3. Roll out SAFE bucket in batches of ~50 with the same YAML validation; dispatch a sample per batch.
4. REVIEW bucket: one file per PR with a written reason (bashism / swallow pattern), manual dispatch proof.
5. Rollback: each batch is a single commit — `git revert` restores prior behavior exactly.

## Canary set proposed

- `.github/workflows/_schedule-fields.yml` — bucket=SAFE_TO_BULK_ADD, runs=1, bashisms=False, swallow_true=0
- `.github/workflows/ab_analysis.yml` — bucket=SAFE_TO_BULK_ADD, runs=10, bashisms=False, swallow_true=1
- `.github/workflows/academic-strategies-daily.yml` — bucket=SAFE_TO_BULK_ADD, runs=5, bashisms=False, swallow_true=0
- `.github/workflows/actions-failure-guardian.yml` — bucket=SAFE_TO_BULK_ADD, runs=4, bashisms=False, swallow_true=0
- `.github/workflows/ai-leaderboard-freshness.yml` — bucket=SAFE_TO_BULK_ADD, runs=7, bashisms=False, swallow_true=0
- `.github/workflows/2hour_challenge.yml` — bucket=NEEDS_REVIEW, runs=4, bashisms=False, swallow_true=3
- `.github/workflows/ai-tournament-pipeline.yml` — bucket=NEEDS_REVIEW, runs=13, bashisms=False, swallow_true=6
- `.github/workflows/disabled/alpha-engine-bond.yml.disabled` — bucket=NEEDS_REVIEW, runs=3, bashisms=False, swallow_true=3
- `.github/workflows/alpha-engine-etf.yml` — bucket=NEEDS_REVIEW, runs=5, bashisms=False, swallow_true=3
- `.github/workflows/alpha-equity-breakout.yml` — bucket=NEEDS_REVIEW, runs=3, bashisms=False, swallow_true=2

## Explicitly deferred
- Any workflow in NEEDS_REVIEW with `|| true` on a writer/commit step (failure must stay loud; see masked-step audit) — `set -e` there is a semantic change, review with the masked-step fixes, not bulk.
- `ci-tests.yml` (mixed continue-on-error/if:always/cancel-cascade) — manual review already required; do not bulk-touch.
- Heredoc-heavy generator steps (e.g. audit-dashboard payload generation) — shell is only the heredoc host; `set -euo pipefail` placement needs per-step review.

## Validation bar per batch
- Fresh run ID from `workflow_dispatch` on the patch branch for each canary/sample.
- Cited log line showing the step ran under bash (`set -x` echo or bash version line) and completed with the intended side-effect.
- Only then record `last_verified_run_id` in the corpus meta (Final State rule).

