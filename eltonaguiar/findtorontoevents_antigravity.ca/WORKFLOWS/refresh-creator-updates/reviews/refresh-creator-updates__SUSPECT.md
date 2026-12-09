# Review stub — refresh-creator-updates.yml

**Status:** SUSPECT — reviewed. **Verdict:** No open scheduled failure; fail-soft upstream handling is robust.

## Trigger / config
- Triggers: `schedule` daily 02:39 UTC, `workflow_dispatch`.
- Job `refresh-updates`: `runs-on: ${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`, `timeout-minutes: 30`. No permissions block (defaults). Concurrency per-ref, cancel-in-progress true.
- Steps: curl `refresh_all_creators.php` (max-time 420s, retry 2) → Python `Check Result` that **treats upstream shared-host errors (5xx, mod_fcgid, 500, DB access denied) as warnings**, and only exits 1 on a genuine non-200 JSON parse without recovery.

## Signal
- ~8 runs, ~15.6 min avg.

## Evidence
- Recent schedules (12/05–12/09) all success. Only current failure is shared branch push (run 48265968941).

## Root cause
- No recurring failure. The workflow is explicitly designed to not fail on 50webs shared-host instability (mod_fcgid timeouts, embedded HTML in 200s), which matches the historical SUSPECT pattern; those are absorbed as warnings.

## Recovered?
- Yes. No action.
