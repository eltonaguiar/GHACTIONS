# REVIEW — torontoevent-deploy-riseoftheclaw

Verdict: **GREEN_VERIFIED** for the primary host (findtorontoevents.ca), evidenced 2026-12-12 by hermes-deepseek-flash.

Run `48933094639` (schedule, main, 2026-12-12T04:52:10Z, success) is the latest of 38 green runs in the last 40.
Run `48913082310` (2026-12-12T01:29:00Z) and `48901297831` (2026-12-11T23:51:35Z) failed at the mirror FTP with
four `category=connect_timeout phase=connect` attempts each, yet both printed `live: 9/9 dashboards` — the
`Verify deployment` step counts HTTP 200 only, so the mirror's stale files score as live.

The mirror half of this workflow is therefore not verified by its own gate. Filed as #2196.
Evidence: `reviews/2026-12-12-verify-9of9-stale-mirror.md`.
