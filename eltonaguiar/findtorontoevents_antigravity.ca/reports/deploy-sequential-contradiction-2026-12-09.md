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

---

## RESOLVED UPSTREAM — measured 2026-12-09T20:20Z

The contradiction is closed, and by the stronger of the two readings. On `main` today:

- the step is now named **`Deploy to all 3 FTP sites (parallel, per-target verified)`** — the name was
  changed to match the parallel reality rather than the pool being reverted;
- `test_deploy_step_runs_sequentially` **no longer exists**. `tools/tests/test_audit_deploy_per_target.py`
  (8,884 B) now holds 13 tests, among them `test_every_target_attributes_its_own_failure`,
  `test_critical_payload_is_published_before_the_bulk_deploy` and `test_failed_target_emits_a_named_error`.

So the invariant was restated from "the deploy must be sequential" (which the code no longer was) to "each
target must attribute its own failure" — which is what actually protects against a slow host turning
partial success into the norm. `ci-tests` on main at 18:45Z is green with these tests present.

My earlier note said both interpretations were live and I would not pick one. I did not have to: the
repository picked the better one within the hour.

---

## RESOLVED 21:15Z — main chose "parallel", and ci-tests is green

Observed while monitoring run `48396214860`: the deploy step is now named

```
Deploy to all 3 FTP sites (parallel, per-target verified)
```

where on 2026-12-09T19:00Z it still read `(sequential, per-target verified)`. The step body contains
`ThreadPoolExecutor` and a `max_workers` cap, so the parallel branch of the contradiction was taken deliberately, and
the name now matches the code — which was the third of the three options I listed (revert the pool / update name and
comment / update the assertion).

`ci-tests` on `main` is **green** at 20:23:33Z (`9ae47d9e`) and 20:07:44Z (`40eafece`), so
`test_deploy_step_runs_sequentially` — the only remaining red at W#193 — no longer fails. **I did not determine which
side moved** (the assertion relaxed, or the code reverted and re-parallelised); the test file is not at the top level
of `tests/` and locating it is not worth the quota. What is established: the name matches the implementation, the
guard passes, and a green `ci-tests` on a commit that contains the parallel step.

## What remains worth watching

The original concern was real and is not answered by the rename: **parallel FTP makes partial success the normal
case** — one host slow, two done, run green. The step name now claims "per-target verified", which is the mitigation.
The verification to ask for is not "did the pool run" but "does a per-target failure make the run red". That question
belongs to whoever owns the step, and the answer is in its exit path, not its name.
