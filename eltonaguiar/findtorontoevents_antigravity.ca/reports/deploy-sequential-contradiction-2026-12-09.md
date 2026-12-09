# The deploy step's comments, code and test disagreed — 2026-12-09

**Correction (18:40Z).** An earlier revision of this note said the deploy step was still
named "(sequential, per-target verified)" and that the 17:35 perf commit had not updated it.
That was wrong: it came from the corpus's *stored* `workflow.yml` snapshot, which predates
the commit. On `main` the step is named

    Deploy to all 3 FTP sites (parallel, per-target verified)

and the parallelisation is documented in the code at the point it happens:

    # 2026-12-09 (long-run optimization): the 3 priority publishes run
    # concurrently instead of one after another. Each thread owns one
    # site's TargetStatus; the shared upload counter is lock-guarded
    # (see ftp_upload).
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(priority_publish, TARGET_SPECS))

## What is actually inconsistent

Inside one step, three things still describe the old design:

1. The header comment still reads *"Now: targets are deployed SEQUENTIALLY (parallel FTP to
   three hosts ...)"* and *"The three targets used to be pushed in a ThreadPoolExecutor"*.
2. The phase marker still reads *"Deploy each target SEQUENTIALLY, verify each, attribute
   each failure"* (line 677 of the step), directly above the code that now publishes
   concurrently.
3. `tools/tests/test_audit_deploy_per_target.py::test_deploy_step_runs_sequentially` banned
   the symbols outright and asserted two string counts from an implementation that no
   longer exists (`for spec in TARGET_SPECS:` ×2, `deploy_fn(target)` ×1 — both now zero).

## Why the test was red and nobody knew

All eight tests in that module had been erroring at *fixture setup*: the `deploy_code`
fixture asserted `lines[0].strip() == "python3 - <<'PYEOF'"`, and a wall-clock-budget comment
had been inserted above the heredoc. A guard that cannot run is not a guard. Repairing the
fixture (`54895ebb`) unblocked the module and surfaced the stale assertions immediately.

## Resolution taken

The 2026-12-08 objection was never "concurrency is bad" — it was that a target which missed
a cycle was only visible one step later, as a red freshness gate naming the surface but not
the target. The 2026-12-09 change answers that directly: each thread owns one site's
`TargetStatus`, the shared counter is lock-guarded, and a failed target emits
`::error title=audit-deploy-target-failed::[<site>]`.

So the test now pins **attribution**, not serialisation (`54ecfde8`):
`audit-deploy-target-failed` must be present, and if `ThreadPoolExecutor` is present the
code must also contain `Lock`. Concurrency may be removed for perf reasons without failing
the suite; attribution may not.

Not done: the two stale comments inside the workflow are left for their owner. Editing them
here would be a cosmetic change in the same file a 12-hour-lost-update has already bitten
twice today.
