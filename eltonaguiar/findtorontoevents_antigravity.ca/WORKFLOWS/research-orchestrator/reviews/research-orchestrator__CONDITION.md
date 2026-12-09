# research-orchestrator — CONDITION (corrected)

**Final classification: CONDITION** (unchanged from prior stub internal classification; prior C7 = HARDEN, evidence below retained as unverified-runs)

## Run signature
- Prior stub (unverified this pass): latest schedule on main 47489801687 success 2026-12-05; latest any 48266163884 failure on `fix/ml-retrain-requirements-pin` (known 0-job phantom, ignored per brief); prior schedule 46117342716 success 2026-11-28.
- This pass: GitHub probe 403 rate-limit 10:22Z (reset 10:44Z) — **runs unverified**, 1 call used then stopped.

## Corrected YAML facts (153 lines)
- Cron `'29 6 * * 6'` (Sat 06:29 UTC) + workflow_dispatch; concurrency workflow-ref group, `cancel-in-progress: false`; permissions `contents: write`; timeout 30 min; no pip cache, no `continue-on-error` keys
- Masking is inline, not coe: P1 `|| echo "::warning::P1 failed..."` (L105); P2/P5/orchestrator/swarm steps `|| true` (L107,109,111,115,118,120) — job stays green when swarm sub-steps fail
- **Corrections to prior stub**: (a) artifact upload EXISTS — `upload-artifact@v6, if: always()`, research/ + index, retention 30d (L143–151), prior "no artifact upload" was wrong; (b) push uses `safe_push.sh` (L141), not a bare 3-retry loop — prior draft item 2 obsolete
- Pre-flight warns on missing swarm keys and continues with reduced pool (L78–79)

## Evidence
- CSV: Q4, 1 run, 2.0 min, 0.0% failure, `GREEN_VERIFIED`, coe=0.
- Prior C7 HARDEN claims (masked `|| true` failures, no cache) verified against YAML above; run-level hiding of masked failures **unverified** this pass. CONDITION retained pending post-reset log check for `::warning::P1 failed` / swarm warnings in green runs.

## Draft fix
1. Replace `|| true` on P2/P5/swarm/orchestrator steps with outcome capture: emit `::error` and collect failures, fail job at end if any core (non-optional-key) step failed.
2. Add `cache: 'pip'` to setup-python (deps pandas/numpy/yfinance/pyyaml hand-installed L69).
3. (Done in current YAML — do not duplicate) artifact upload + safe_push already present.
