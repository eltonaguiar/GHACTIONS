# Review stub — cross-aggregator.yml (SILENT) [corpus exception: sweep CLEAN, corpus SILENT_FAILURE]

- **Repo / path:** `.github/workflows/cross-aggregator.yml`
- **Prompt signature:** schedule Q2, 379 runs, 1344 min, `file_not_found:494`, corpus verdict **SILENT_FAILURE**
- **Trigger (YAML):** schedule `40,10 * * * *` (:10 and :40 hourly) + `workflow_dispatch`
- **Concurrency:** group `cross-system-signal-aggregator`, `cancel-in-progress: false`, `queue: max`
- **Timeout:** 35 min (job `aggregate`)
- **Cache:** none
- **continue-on-error:** 3 explicit steps (`Smart Money equity scan`, `Push signal aggregator picks to audit trail`, `Forward-test top picks`) + 6+ shell-masked steps (`|| echo "... failed (non-fatal)"`: strategy_registry, super_signal, discord_notify, FreshPicks inline script, consensus_outcome_tracker, dna_master_tracker)

## Latest-run evidence (main only)
| Run ID | Event | Conclusion | Created (UTC) |
|---|---|---|---|
| 48277634870 | schedule | in_progress | 2026-12-09T10:06:14Z |
| 48272701664 | schedule | success | 2026-12-09T09:37:47Z |
| 48267426892 | schedule | success | 2026-12-09T09:07:03Z |

Note (ignored per brief): 48266097303 push `failure` on `fix/ml-retrain-requirements-pin` = known 0-job conflict-marker phantom.

Latest failing main schedule run: **47505794218** (2026-12-05T09:44:32Z), job `aggregate` (145629660516) `failure` at step 2 `Checkout repository` (steps 3–16 skipped) — same 2026-12-05 checkout incident as signal-recorder/forward-tracking-v2:
```
##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled
The process '/usr/bin/git' failed with exit code 128
```

Green run 48272701664: no failed steps, 0 tracebacks, 0 emitted `(non-fatal)` failures, 0 `FileNotFound`/`not found` lines (corpus `file_not_found:494` string **not reproduced today** — it is a Q2-aggregate count, presumably handled/missing-source skips in older logs), aggregator completed (`Symbols analyzed: 28`, `Consensus picks: 5`, `[AUDIT] Run 2f4bd758... logged: 146 raw, 5 consensus`), `Push succeeded on attempt 1`.

**But silent data loss inside the green aggregator step** (`cross-aggregator_48272701664.log`, ×116 in this one run):
```
MySQL record_raw_pick wrote no rows for 8badcb20-832c-45cb-9fa4-a6e891dd6815 (run 2f4bd758-8681-43cf-9f2b-6065a8428855); removing the SQLite row so the pick is not counted a...
MySQL record_raw_pick wrote no rows for e106a0ed-1834-442a-93b6-50285b1eb413 (run 2f4bd758-...); removing the SQLite row so the pick is not counted a...
```
(count = 116 lines matching `wrote no rows`)

## Root cause / status
**ACTIVE_SILENT_FAILURE — confirmed in substance, signature evolved.** Sweep sees green; corpus is right that success conclusion ≠ success work: (1) Dec-05 checkout reds are recovered (not the silent issue), (2) today's core aggregator silently drops 116 raw picks at the MySQL `record_raw_pick` boundary and still reports `[AUDIT] ... 146 raw` logged, exits 0, commits/pushes; (3) YAML's 3× `continue-on-error` + blanket `|| echo (non-fatal)` means any of Smart Money / Super Signal / Discord / FreshPicks / outcome-tracker / audit-push failures also stay invisible (none fired in latest run). The Q2 `file_not_found:494` occurrences are not in today's log.

## Disposition + draft fix
- **Disposition:** SILENT — ACTIVE. Do not close on green runs.
- **Draft fix:** (1) fix `record_raw_pick` MySQL insert (constraint/dup — log the underlying DB error, not just “wrote no rows”); (2) add a verdict step: fail (or `::error` + summary) if no-row count >0 / `data/aggregated_picks.json` missing-or-empty / expected non-fatal step outputs absent; (3) remove `continue-on-error`/`|| echo` from core steps (keep only for Discord notify), replacing with explicit output checks so missing source files (`file_not_found`) surface as a counted warning list.
