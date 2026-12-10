# cross-aggregator - masked-writer evidence 2026-12-10

**Finding: 3 `continue-on-error: true` writer steps can fail silently while the job stays green.**

## Context

- workflow: `.github/workflows/cross-aggregator.yml` (slug `cross-aggregator`)
- corpus verdict: `SILENT_FAILURE` (REVIEW-EVIDENCE-2026-12-09.md, missing_file x200 / error_line x26)
- peer PR **#2026** (`fix/cross-aggregator-unmask`, head `60270a3c`) is in flight to unmask these steps.
- latest scheduled run: `48552649928` (2026-12-10T13:06:37Z) conclusion `success`; `Send Discord consensus alert`
  and `Notify sandbox on failure` steps skipped (Discord-disable owner directive, #2033). A green job is not proof the writers ran.

## Masked writer steps (continue-on-error: true)

| line | step | writer effect |
|------|------|---------------|
| 59  | `Smart Money equity scan` (`python smart_money/scanner.py \|\| echo ...`) | writes smart-money active picks |
| 204 | `Push signal aggregator picks to audit trail` (`python signal_aggregator/audit_push.py`) | pushes aggregated picks to audit trail |
| 218 | `Forward-test top picks` (`python -m cross_aggregation.forward_test_tracker \|\| echo ...`) | writes forward-test results |

Because each carries `continue-on-error: true` and the shell `|| echo` swallows the exit code, a failing writer
emits no `::error` and the job still concludes `success`. Downstream readers (52 across the repo per
`output_chain_auto` in meta.json) then consume a stale or absent book without any red signal.

## Evidence

- workflow.yml `WORKFLOWS/cross-aggregator/workflow.yml`: `continue-on-error: true` at lines 59, 204, 218.
- stored workflow.yml sha256 `4b0978b88e8086f890750fc477f8f95a0f1fa15525145d7337f980b214c66ec8` (meta.json).
- latest scheduled runs 7549-7551 (2026-12-10) fetched via `gh api .../actions/workflows/cross-aggregator.yml/runs`, all `success`.
- PR #2026 (peer, in flight) actionlint FAILS on unrelated structural errors in
  `rapid-validation-CLAUDECODE_Feb152026.yml:52-53` (`RA_DB_USER`/`RA_DB_PASS` stray keys), run `48552464363`.

## Next check

- After #2026 merges, confirm `continue-on-error: true` is gone from these three steps and that a forced
  `audit_push.py` failure makes the job red (exit non-zero, no `|| echo` swallow).

## Provenance

- judged from workflow.yml code inspection + run conclusions, not from a single run log.
- no gate weakened; no verdict overwritten (existing corpus verdict SILENT_FAILURE retained).
