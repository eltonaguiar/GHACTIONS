# Review stub — provenance-verify.yml (CONDITION)

- **Repo / path:** `.github/workflows/provenance-verify.yml` (160 lines, job `verify`, ubuntu-latest)
- **Triggers:** schedule `53 * * * *` (hourly :53) + push[main only, provenance paths — main-only is load-bearing, documented in-file: branch runs + `[skip ci]` anchor commits suppress all checks on PRs] + workflow_dispatch
- **Given signature:** Q2, 235 runs, 281 min, `401:1`, `rate_limited:1` (~0.4% each — rare)
- Note: push failures on `fix/ml-retrain-requirements-pin` are the known 0-job conflict-marker phantom (0.0 min) — ignored.

## Recent evidence (main)
Last 100 main runs (2026-12-05T11:55Z → 2026-12-09T09:57Z): **100/100 success**, durations 0.8–1.5m.
| Run ID | Event | Conclusion | Wall | Created |
|---|---|---|---|---|
| 48276027805 | schedule | success | 1.2m | 2026-12-09T09:57Z |
| 48265807561 | schedule | success | 0.9m | 2026-12-09T08:57Z |
| 48256487464 | schedule | success | 0.9m | 2026-12-09T07:57Z |
| 48248458849 | schedule | success | 0.8m | 2026-12-09T07:01Z |

Latest failure (main): **47501573633** (2026-12-05T08:55Z, schedule, job 145616568154 `verify`, ~0.8m). The gate logic itself ran (selftest/verify/resolver — resolver pass emitted the designed `::warning::resolver pass failed (network/API/empty); gate still runs`), then the commit step failed: `ERROR: Token validation failed (HTTP 401): Bad credentials` at `safe_push.sh` → exit 1. Same Dec 5 bad-token morning as live_tracker; zero failures in the ~100 hourly runs since.

## YAML facts
- **concurrency:** `auto-commit-main-${workflow}`, `cancel-in-progress:false` (per-workflow writer group; in-file warns against a global serializer).
- **timeout:** `timeout-minutes:15` vs 0.8–1.5m typical execution.
- **cache:** none (setup-python 3.12, no cache config; `pip install pandas yfinance` per run); checkout `fetch-depth:1`.
- **continue-on-error:** 0 — by design ("FAILS the job on a broken chain — this one must be able to go red"). Deliberate soft spots only: resolver `--resolve` wrapped (`if ! ... ::warning`, never blocks gate) and `--status || true`; anchor commit gated on `steps.verify.outcome == 'success'`.
- **External/push retry:** commit via `bash .github/scripts/safe_push.sh` with `SAFE_PUSH_BUDGET_SEC=270` + jitter (retired hand-rolled deepen/rebase/sleep loop, 2026-12-04); token `GH_PAT || github.token`. Cheap path: no network except resolver yfinance pass.

## Classification: **CLEAN**
Signature is negligible (401:1, rate_limited:1 in 235 runs), the single recent failure is the Dec 5 external token blip correctly surfaced by safe_push (not masked), and the file is already hardened for its purpose: blocking gate, main-only push trigger, per-workflow writer concurrency, safe_push budget/jitter, honest resolver warning. 100/100 recent main runs green at ~1m each. No actionable hardening from current evidence.

## Evidence notes
- Runs (recent, main-100, status=failure), Dec 5 failure log grepped to first error lines. No full log dumped.
