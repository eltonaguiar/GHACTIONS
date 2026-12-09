# REVIEW — deploy-fc-frontend

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 123
Evidence: run_id 48164839189 (success 2026-12-08T21:25:29Z main, push) · log_line: meta verdict_note “parallel review: recent runs success” · side_effect: FTP deploy favcreators/docs → torontoevent.net/fc/ + findtorontoevents.ca/fc/, curl-verify both.
Performance: avg 0.86–1.0m, 0 failures/waste (n=3 small-sample caveat). Caching: NONE FOUND (checkout only, stdlib ftplib). Skipped: NOT IN MIRROR. Log pull: NO — mirror-only, collector log evidence cited.
Trigger correction: push (favcreators/docs/**) + dispatch only; crons 0 (sheet “schedule” label stale).
**Verdict: KEEP** — verified deploy side-effect, ~1m cost. Would change if: failures/waste at larger n, duplicate /fc/ deploy found, or favcreators/docs deployment discontinued.
