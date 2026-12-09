# audit-dashboard — GREEN_VERIFIED (intermittent /audit 404 upstream)
**Review:** 2026-12-08 22:36:10 (in-parent, live runs)
**Verdict:** GREEN_VERIFIED — latest 3 schedule runs success (48128876395, 48163039009, 48197484764); 1 in_progress.
**Known failure class:** runs 48064266803 / 48091576125 failed on /audit/data/dashboard_data.json HTTP 404 / resolve-active-picks — root cause is live_tracker.yml keep_files=false hourly publish wiping /audit (blocked card t_e795051e). Not this workflow's own defect.
**Evidence:** 48197484764 success; 48091576125 failure on 'Resolve active picks' step.
**Next run must show:** success; /audit restored once t_e795051e resolved.
