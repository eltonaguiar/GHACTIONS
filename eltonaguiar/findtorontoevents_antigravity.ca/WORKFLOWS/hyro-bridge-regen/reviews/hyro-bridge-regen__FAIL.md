# Review stub — hyro-bridge-regen.yml (FAIL)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow: `hyro-bridge-regen.yml`
- Review date: 2026-12-09
- Sweep signature (Q4): 8 runs, `module_not_found:1` `file_not_found:1`

## Run evidence (id / conclusion / date)

| Run id | Conclusion | Trigger | Date (UTC) | Notes |
|---|---|---|---|---|
| 48266015343 | failure | push (branch `fix/ml-retrain-requirements-pin`) | 2026-12-09 08:58 | **0 jobs** (phantom run) |
| 48237193382 | success | schedule (daily 05:35) | 2026-12-09 05:35 | — |
| 47994965620 | success | schedule | 2026-12-08 05:31 | — |
| 47757105935 | success | schedule | 2026-12-07 05:32 | — |

All **scheduled** runs in Q4 **succeeded**. The `failure` run above is a push-triggered
phantom run with 0 jobs. The `module_not_found`/`file_not_found` sweep signatures are
historical — the workflow comments explicitly note past failures ("had been failing 5+
days with ModuleNotFoundError; hyro_quan_bridge.json was 20 days stale") that are now
covered by a `pip install` step and a pre-state `FileNotFoundError` guard.

## Error snippet (signatures referenced in code comments; current scheduled runs clean)

```
# 2026-05-08: tools/hyro_quan_bridge.py imports numpy at module load. Workflow had been
# failing 5+ days with ModuleNotFoundError; hyro_quan_bridge.json was 20 days stale.
python -m pip install --quiet pyyaml numpy pandas requests
...
except FileNotFoundError:
    print("PRE: bridge file missing — first run")
```

Confirmed in the 2026-12-09 05:35 schedule run log: the `FileNotFoundError` branch is
handled gracefully (prints `PRE: bridge file missing — first run`) and the run concludes
success. No live failing step in Q4 scheduled runs.

## YAML facts

- Trigger: `schedule` cron `27 5 * * *` + `workflow_dispatch` (with `symbols`/`days` inputs).
- `permissions: contents: write`.
- Concurrency: group `hyro-bridge-regen`, `cancel-in-progress: false`.
- `timeout-minutes: 45` (bumped from 15 on 2026-05-09 after a cancelled mid-write run).
- Steps: install deps (pyyaml/numpy/pandas/requests) → resolve symbols → verify writer +
  pre-state → regenerate (atomic write via `tools/hyro_quan_bridge.py --save`, refusal
  exit 2 handled as soft-fail) → verify post-state / symbol count → commit bridge.

## Root cause (diagnosis)

1. **Historical `module_not_found`:** `tools/hyro_quan_bridge.py` imports `numpy` at
   module load; before the `pip install` step was added, scheduled runs died with
   `ModuleNotFoundError` and the bridge JSON went stale (20 days). **Now mitigated** by
   the install step in the YAML.
2. **Historical `file_not_found`:** first-run / missing `hyro_quan_bridge.json` is handled
   by the `FileNotFoundError` guard in the pre-state step; verified working in the latest
   scheduled run.
3. **Phantom push failure:** the lone `failure` run is a 0-job push-triggered run on a
   feature branch, not a scheduled-pipeline failure.

## Draft fix

- Keep the `pip install --quiet pyyaml numpy pandas requests` step (it resolves the
  `module_not_found` root cause).
- Pin dependency versions in a `requirements.txt` and use `setup-python` `cache: pip`
  (independent `pip install` ` run is fine but slower/less reproducible).
- Consider making the post-state `sys.exit(2)` (fewer than 5 symbols after regen) a
  *non-fatal* `::warning` + no-commit instead of a run-failing exit, so a transient API
  tick does not hard-fail the scheduled job.
- The 0-job push failures on `fix/ml-retrain-requirements-pin` should be cleared up by
  fixing the branch config (out of scope for this file's scheduled logic).
