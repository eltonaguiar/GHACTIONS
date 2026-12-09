# Review: hub-sync

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48406803824 (#4381, schedule, main, 2026-12-09T21:14Z)

## Evidence
| line | meaning |
|---|---|
| `[main b567342d] Sync hub data 21:15 [skip ci]` | hub data committed |
| `source-reversion-guard: OK no protected source path is stale vs origin/main` | guard passed |
| `PYTHONPATH=. python signal_recorder/export_hub_combos.py \|\| echo "::warning::Combo export failed — check signal_recorder module"` | combo export can fail without failing the job |

## Note
The combo-export step is allow-to-fail with a warning that names the module to check. That is a reasonable escape hatch
for a derived artifact, but it means "hub synced" does not imply "combos exported" - worth knowing when reading the hub.
