# Review stub — dna_strategy_pipeline.yml

**Status:** SUSPECT — reviewed. **Verdict:** Real historical failing step identified (`Generate Picks`, file-descriptor exhaustion); recovered — recent schedules green.

## Trigger / config
- Triggers: `schedule` every 4h (cron `30 */4 * * *`), `push` (main, `genome/**` with negation exclusions), `workflow_dispatch`.
- Multi-job DAG: `evolve-strategies` (45m) → `generate-picks` (60m) → `phoenix-revival` (30m) → `factory-register` (30m) → `check-promotions` (5m) → `evaluate-promotions` (30m) → `notify`.
- Permissions `contents: write`. Concurrency `dna-strategy`, cancel-in-progress **false** (flipped from true 2026-04-27 because the chain exceeds the 4h window). env PYTHON_VERSION 3.10. Pip cache used.

## Signal
- ~56 runs, ~10.4 min avg. **49 scheduled failures** historically (the largest scheduled-failure count in this set).

## Evidence
- Failing step (run 41865449984, 11/04 16:15): **`Generate Picks`** with:
  `OSError: [Errno 24] Too many open files: '…/alpha_engine/__init__.py'` during `generate_picks()` import chain (deprecation warnings precede it). The rest of the chain (evolve, factory-register, notify) succeeded.
- Recent schedules (12/09 00:45, 04:36, 08:35) **all success**. Only current failure is shared branch push (12/09 08:59).

## Root cause
- File-descriptor (ulimit/fd) exhaustion inside the import-heavy `generate_picks.py` — intermittent, likely on saturated runners. High confidence from the explicit OSError Errno 24 traceback.

## Recovered?
- Yes for current runs. Since it is fd-bound and intermittent, keep an eye on `Generate Picks`; if it recurs, pin the runner or reduce concurrent open handles in `generate_picks.py`.

## Recommend
- Add a `::warning::`/retry on the `Generate Picks` step, or bump the runner’s `ulimit -n`, to make the intermittent fd exhaustion non-fatal.
