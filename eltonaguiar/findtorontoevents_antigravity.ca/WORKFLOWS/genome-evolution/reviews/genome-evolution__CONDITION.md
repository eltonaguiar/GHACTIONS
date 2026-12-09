# genome-evolution — CONDITION (corrected)

**Final classification: CONDITION** (was RECOVERED in prior F3 stub — changed, marker claim retracted)

## Retraction
Prior F3 stub claimed conflict markers in checkout/setup-python/Discord blocks and "runtime is functional" despite them. **FALSE on main snapshot**: targeted marker grep 2026-12-09 = 0 hits; actions are cleanly pinned checkout@v6 / setup-python@v6 (prior stub's v6/v7 mix likewise absent).

## Corrected YAML facts (129 lines)
- Name: `Strategy Genome Evolution`; cron `'45 6 * * 0'` (Sun 06:45 UTC) + `workflow_dispatch` (generations/population/mode inputs)
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`
- No `permissions:` block; timeout 30 min; `runs-on: ${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`; setup-python@v6 py3.13, **no pip cache**
- No `continue-on-error` anywhere (coe=0); failure-notify step `if: failure()` → `notify-failure.sh` (L122–126)
- Install: bare `pip install pandas numpy scipy` (L46), no requirements.txt
- Price-refresh inline Python (L48–91): per-symbol `SKIP {sym}: all endpoints failed` printed and loop continues — partial data does not fail the step
- Runs `quant_lab/strategy_genome.py`, commits `quant_lab/genome_results/` via `safe_push.sh`; no artifact upload

## Evidence
- CSV: Q4, **1 run, 19.0 min** (of 30 timeout), 0.0% failure in window but verdict `PROVISIONAL_GREEN` — note: "recent window contains failures; pending log re-check". Prior failures **not rechecked this pass** (GitHub 403 probe 10:22Z, reset 10:44Z).
- CONDITION (not RECOVERED): provisional CSV verdict + silent partial-price-fetch + no output assert.

## Draft fix
1. Zero-row assert after evolution: newest `genome_results_*.json` exists, non-empty, and mtime is this run — else `::error` exit 1.
2. Price-fetch assert: fail if fetched symbols < expected list (10) instead of per-symbol SKIP-and-continue.
3. Add `cache: 'pip'`; add `upload-artifact@v6` (`if: always()`) for genome_results.
