# value_resolver_quarterly — CONDITION (corrected)

**Final classification: CONDITION** (unchanged; prior C7 = RECOVERED, retained as prior claim)

## Run signature
- Prior stub (unverified this pass): latest schedule main 36830228505 success 2026-10-01T07:25:25Z; prior 28504296431 success 2026-07-01. Quarterly cadence → next Jan 2027.
- This pass: GitHub 403 rate-limit 10:22Z (reset 10:44Z) — **runs unverified**.

## Corrected YAML facts (171 lines)
- Cron `'35 7 1 */3 *'` (07:35 UTC, 1st of Jan/Apr/Jul/Oct) + workflow_dispatch; permissions `contents: read`; timeout 45 min; `runs-on: ${{ inputs.runner || 'ubuntu-latest' }}`
- Concurrency group still contains dead expression `ueps-value-resolver-${{ github.event_name == 'push' && 'push' || 'cron' }}` (L42, no push trigger declared); `cancel-in-progress: false` literal — comment at L43–45 claims "pinned", but group expression itself was not pinned (prior stub correct on this)
- Opt-in sidecar pattern identical to swing: module guard for `alpha_engine.value_resolver_runner` (absent in this snapshot — verified locally), `::warning::... not found — skipping (opt-in sidecar)` (L92)
- coe ×3: resolver (L98), upload (L121), closure-count summary (L150); uploads/summaries `if: always()`, retention 365d per prior stub (unverified line-level); checkout fetch-depth 0; no pip cache

## Evidence
- CSV: quadrant `Q?`, **runs=0**, verdict `GREEN_VERIFIED` (parse artefact — no Q4 runs exist yet; do not read as verified), coe=3, max_timeout 45.
- Prior C7 RECOVERED rationale verified in YAML (scoped coe + always-artifacts). CONDITION retained: scheduled quarterly run can no-op green on module-absent warning; zero Q4 evidence.

## Draft fix
1. Pin group to literal `ueps-value-resolver-cron`; add `cache: 'pip'`.
2. Zero-row assert: when module present and closures JSON located, assert resolver outcome success and closure count ≥0 explicitly reported — missing module on a *scheduled* run → `::error` after runner ships.
3. Keep coe off the resolver step itself once module exists.
