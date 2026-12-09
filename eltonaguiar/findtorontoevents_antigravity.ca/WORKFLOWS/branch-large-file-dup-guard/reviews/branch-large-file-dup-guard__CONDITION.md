# Review stub — branch-large-file-dup-guard.yml (CONDITION)

- **Repo / path:** `.github/workflows/branch-large-file-dup-guard.yml` (354 lines, job `detect-duplicate-large-blobs`, ubuntu-latest)
- **Triggers:** schedule `19 6 * * 0` (Sun 06:00 UTC, weekly) + workflow_dispatch(min_size_mb=20, min_branch_copies=3, fail_on_findings=true). **Push trigger removed 2026-11-16** (in-file: was firing on every non-main push across ~213 branches, 0/30 completed, 15m cap guaranteed mid-scan kill).
- **Given signature:** Q4, 4 runs, 741 min (185m avg) — **stale/skewed, see honest re-check below**
- Note: push failures on `fix/ml-retrain-requirements-pin` are the known 0-job conflict-marker phantom (0.0 min) — ignored.

## Honest current-duration verification (prior "cut to 3.8m" claim)
Claim is **partly true for job execution on dispatch, false as a general wall-clock avg**:
| Run ID | Event | Conclusion | Wall (created→updated) | Job execution |
|---|---|---|---|---|
| 48213939782 | workflow_dispatch main | failure | **63.1m** | **3.5m** (03:32:16–03:35:43Z; queued ~60m before start 02:32→03:32) |
| 47618362785 | schedule main | success | **12.5m** | **12.5m** (06:31:48–06:44:17Z, no queue wait) |

So: recent **schedule avg = 12.5m (n=1 recent schedule)**, not 185m and not 3.8m. The 741m/4-run historical avg is dominated by pre-fix Dec 4 cancelled push pileups (e.g. 47387494864: 365m wall, cancelled, rescue branch). Main-branch run count is now tiny (weekly).

Latest main failure 48213939782 is **intentional, not a timeout**: scan found `findings (not on main): 14`, `FAIL_ON_FINDINGS=true` → `##[error]Process completed with exit code 1` at the enforce step (job 148022995625, 3.5m). Schedule runs use `FAIL_ON_FINDINGS=false` (line 94) → green with findings.

## YAML facts
- **concurrency:** global `branch-large-file-dup-guard`, `cancel-in-progress:false` (serialize; newest-only logic documented).
- **timeout:** `timeout-minutes:30` — **comment stale**: lines 57–60 say "Raised to 180" but actual value is 30. Bounded scan makes 30 plausible (see below); fix the comment or the value.
- **cache:** none; checkout `fetch-depth:1, filter:blob:none` (partial clone).
- **continue-on-error:** 0.
- **Retries/external:** git fetch of all branch refs retried 4× with `sleep attempt*10` (10/20/30s), then degrade-to-warning instead of failing guard; scan bounded to `MAX_BRANCHES=8` newest branches (was all ~213), per-branch `git ls-tree` subprocess `timeout=150` with skip-on-timeout. Worst case 8×150s=20m + fetch fits 30m cap, consistent with 12.5m schedule observation.

## Classification: **RECOVERED**
Root cause (unbounded per-push full-repo scan vs 15m cap) is fixed in-file: push trigger removed, scan capped at 8 branches with per-ref timeout, fetch retry added. Weekly schedule completes green in 12.5m; the only recent main failure is the designed fail-on-findings gate. Historical 185m avg describes the removed push-pileup era, not current behaviour.
Watch: stale "raised to 180" comment vs actual 30m; dispatch wall-clock inflated by runner queue (60m) — do not quote 3.8m as run avg.

## Evidence notes
- Durations computed from created_at/updated_at + job started/completed; failing dispatch log grepped (findings=14, exit 1 at enforce step). No full log dumped.
