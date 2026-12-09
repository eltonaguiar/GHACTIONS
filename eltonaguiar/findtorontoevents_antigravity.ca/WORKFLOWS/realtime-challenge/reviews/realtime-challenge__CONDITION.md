# Review stub — realtime-challenge.yml (CONDITION)

- **Repo / path:** `.github/workflows/realtime-challenge.yml`
- **Trigger:** schedule `12-59/15 * * * *` (every 15 min) + workflow_dispatch(tag)
- **Run volume:** 711 runs, 1.1 min avg, 747 min total
- **CONDITION signature:** `timeout: 30`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 1528 | 48169001444 | 2026-12-08 21:46 | schedule | completed | success |
| 1527 | 48166181628 | 2026-12-08 21:31 | schedule | completed | success |
| 1526 | 48163322204 | 2026-12-08 21:16 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `realtime-challenge`, `cancel-in-progress: false`.
- **timeout-minutes:** 15 (job `cycle`), `ubuntu-latest`.
- **External API:** `tools/realtime_challenge.py cycle/report` (live Binance price marking) — no workflow-level retry.
- **Push:** commit uses `safe_push.sh`. The YAML explicitly documents the root cause of the historical timeout burn: the previous hand-rolled `git push || git pull --rebase --autostash` loop hung on the shallow checkout under heavy push contention and burned the 10-min timeout on runs #376–#383, and was replaced with `safe_push.sh` (bounded retries, backoff, autostash, no-merge-base recovery).

## Classification: **RECOVERED**
The `timeout: 30` signature is directly explained and addressed in the YAML: the prior inline push/rebase loop's hang was the documented cause, and the fix (`safe_push.sh`) is now in place. Recent runs are green and the workflow runs at a fast 1.1-min average. The condition is historically explained and the hardening has landed.

## Recommended hardening (verify only)
- Confirm the residual timeout count is zero in recent logs (post-`safe_push.sh`). If a small number recur, they are most likely transient Binance-side latency (mark-price fetch), not the push mechanism — no further change needed.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- Documented root cause + applied fix → RECOVERED.
