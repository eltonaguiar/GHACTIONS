# REVIEW — deploy-fte-events-json

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 126
Evidence: run_id 48233853192 (success 2026-12-09T05:10:47Z main) · log_line: meta verdict_note “parallel review: recent runs success” · side_effect: FTP-upload `next/events.json` (+optional last_update/metadata), verify live counts; queue:max in shared fte-ftp-deploy group.
Performance: avg 1.0–1.39m, 0 failures/waste. Caching: NONE FOUND (checkout only, stdlib ftplib). Skipped: NOT IN MIRROR. Log pull: NO — mirror-only, collector log run 47991958445 cited.
Trigger correction: workflow_run after “Scrape events” + dispatch; crons 0 (sheet label stale).
**Verdict: KEEP** — load-bearing live feed deploy, cheap/green. Would change if: failures/waste appear, duplicate events deploy identified, or Scrape events absorbs deployment.
