# Review stub — db-freshness-guardian.yml (SUSPECT) [corpus: GREEN_VERIFIED + ACTIVE_SILENT_FAILURE note]

- **Repo / path:** `.github/workflows/db-freshness-guardian.yml`
- **Prompt signature:** schedule Q1, 250 runs, 322 min, 11.32% fail, `failed_step:9`
- **Trigger (YAML):** schedule `12 * * * *` (hourly) + `push` to main on `tools/db_freshness_check.py`/this file + `workflow_dispatch`
- **Concurrency:** group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`
- **Timeout:** 30 min (job `freshness-check`); **Cache:** `pip`
- **continue-on-error:** 0 explicit — but functionally masked: step `Run DB freshness check` captures rc (0 GREEN/1 YELLOW/2 RED) and `exit 0`s (except undocumented rc), deferring to `Freshness verdict ... --strict` (`if: always()`). YAML comments document this replaced a literal `continue-on-error: true` (2026-12-08, run 47764851843) that had made YELLOW print `##[error]...exit code 1` under a “success” label.

## Latest-run evidence (main only)
| Run ID | Event | Conclusion | Created (UTC) |
|---|---|---|---|
| 48269283411 | schedule | success | 2026-12-09T09:17:54Z |
| 48259996053 | schedule | success | 2026-12-09T08:20:55Z |
| 48250739100 | schedule | success | 2026-12-09T07:17:24Z |

Note (ignored per brief): 48266057661 push `failure` on `fix/ml-retrain-requirements-pin` = known 0-job conflict-marker phantom.

**Masked-step check (brief's special instruction):** latest schedule greens are *genuinely* GREEN, not masked — `INFO Freshness report written: ... (overall=GREEN)` in both 48269283411 and 48259996053, verdict step success, no emitted `::warning/::error title=DB freshness::`.

Latest failing main run: **48217117576** (push, 2026-12-09T02:57:13Z), job `DB Freshness Check` (148007671424) `failure` at step 6 `Freshness verdict (RED fails, absent DB secrets do not)` (corpus `failed_step:9` reflects older step numbering; current YAML has 7 steps incl. Set-up-job).

Quoted errors (`db-freshness_48217117576.log`):
```
INFO Freshness report written: .../audit_dashboard/data/db_freshness.json (overall=RED)
INFO Overall DB freshness: RED
##[error]RED - real staleness; the verdict step below decides whether this fails the job
##[error]DB freshness RED -- genuine staleness in: status_standardization. status_standardization: minutes_stale=None (last=None)
##[error]Process completed with exit code 1.
```

## Root cause / status
**Guard WORKING (not silent today); underlying staleness intermittent.** At 02:57 UTC `status_standardization` had `last=None` (no rows/timestamp → RED) and verdict correctly failed the job; by 06:25–09:17 schedule runs overall=GREEN. The corpus `ACTIVE_SILENT_FAILURE` path is real by design, however: verdict *passes* RED when every RED is a connect error (“absent DB secrets do not [fail]”, annotated unverified), and passes YELLOW outright — when DB secrets/connectivity break, the hourly guard goes green-but-blind. That did **not** occur in the latest schedule runs checked (secrets present: GREEN/RED real data).

## Disposition + draft fix
- **Disposition:** SUSPECT — ACTIVE intermittent (genuine REDs ~11% per corpus), with a designed silent-pass escape hatch. Not a YAML syntax failure.
- **Draft fix:** (1) upstream — ensure `status_standardization` writer populates a timestamp or exclude legitimately-empty table in `db_freshness_check.py`; (2) YAML/verdict — make consecutive RED-connect-error/unverified runs fail after N (e.g. artifact counter) or emit a job-summary `UNVERIFIED` that a digest workflow alerts on, so missing secrets cannot stay silently green indefinitely.
