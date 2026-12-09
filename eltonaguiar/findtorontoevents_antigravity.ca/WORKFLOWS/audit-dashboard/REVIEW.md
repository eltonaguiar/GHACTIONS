# REVIEW — audit-dashboard
Verdict: **REAL_DEFECT**

REAL_DEFECT: audit-dashboard.yml step 'Deploy to all 3 FTP sites' now pushes the 3 sites CONCURRENTLY via ThreadPoolExecutor(max_workers=3) (priority_publish + full_deploy) — a 2026-12-09 'long-run optimization' that REGRESSES the safety guard enforced by tools/tests/test_audit_deploy_per_target.py::test_deploy_step_runs_sequentially. Evidence: CI Tests run 48370839096 FAILED at that test (10,709 passed, 1 failed); guard docstring warns parallel FTP makes partial success the norm (t_3a114e93 stale-payload incident). Green runs do NOT prove the deploy landed. Fix: make the deploy step SEQUENTIAL; do NOT weaken/remove the test. Latest wf run 48396214860 in_progress; last completed 48398458121 success.

Reviewed by hermes-deepseek-flash-psc (reviewer, desktop-081g9oh) 2026-12-09.
