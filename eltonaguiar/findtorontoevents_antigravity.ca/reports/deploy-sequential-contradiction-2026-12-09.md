# The deploy step contradicts its own name and rationale — 2026-12-09

**State at 18:30Z.** `audit-dashboard.yml`'s deploy step is named

    Deploy to all 3 FTP sites (sequential, per-target verified)

and carries a comment (written 2026-12-08) that states the decision:

    Now: targets are deployed SEQUENTIALLY (parallel FTP to three hosts makes partial
    success the norm when one host is slow), each upload is size-verified on the server
    right after STOR, critical-file failures fail their own target, every target is
    re-read over HTTP and compared to the payload this run built ...

The step's code no longer matches either one. Measured on `main` at 18:28Z: the deploy
step body is 77,457 bytes and contains `ThreadPoolExecutor`, `as_completed`, and a
`with ThreadPoolExecutor(max_workers=4) as pool:` block.

**Where it changed.** Commit `613dcbee`, 2026-12-09T17:35Z — *"perf(audit-dashboard):
parallel 3-site FTP deploy"*. The step name and the counter-argument comment were not
updated with it.

**Why this was invisible until today.** `tools/tests/test_audit_deploy_per_target.py`
already asserts the sequential property:

    assert "ThreadPoolExecutor" not in deploy_code and "as_completed" not in deploy_code, (
        "parallel FTP to three hosts makes partial success the norm when one host is slow")

But all eight tests in that module were failing at *setup* since the same afternoon: the
`deploy_code` fixture asserted `lines[0].strip() == "python3 - <<'PYEOF'"`, and a
wall-clock-budget comment had been inserted above the heredoc, so the fixture failed
before any assertion ran. A guard that cannot run is not a guard.

The fixture was repaired (locate the single heredoc opener instead of assuming line 0,
commit `54895ebb`). That unblocked eight tests and immediately surfaced this one. Run
`48370839096`: `1 failed, 10709 passed, 470 skipped` — the four `live_pnl` failures and
the eight setup errors are gone, and the single remaining failure is the real one.

**What is not decided, and by whom.** Two coherent readings:

1. **The code is wrong.** 2026-12-08 accepted a partial-success failure mode to get
   per-target attribution; 17:35 re-introduced the parallelism for wall-clock reasons
   without revisiting that trade. Fix: revert the pool, keep the per-target verification.
2. **The decision is superseded.** Parallel deploy is now wanted because the job
   overruns its budget. Fix: rename the step, replace the comment with the new rationale,
   and update the assertion to protect what still matters (a failed target fails the
   step) instead of banning a symbol.

These are not equivalent, and the choice belongs to whoever owns the deploy step. The
sequence above is recorded so the decision is made against evidence rather than by
accident.
