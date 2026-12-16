# Spike Scanner Failure - VERIFIED

**Tick:** T233 (2026-12-16)
**Run:** 49736625427 (2026-12-16T06:52:26Z)
**Workflow:** .github/workflows/spike-scanner.yml (schedule on main)

**Defect:** Spike Scanner step failed with exit code 1. The curl command returned an HTML page instead of the expected JSON response.

**Verdict:** FAIL. The Spike Scanner could not complete because the server returned a Cloudflare challenge page rather than the expected scan confirmation.

**Evidence (latest run):**
- Run 49736625427 (2026-12-16T06:52:26Z) — failure: ##[error]Spike scan rejected or failed (body above). Reconcile secrets.LIVE_MONITOR_KEY with the server-side key. Ref #2324.; ##[error]Process completed with exit code 1.
  - Verbatim runtime log line: 2026-12-16T06:52:27.7601989Z ##[error]Spike scan rejected or failed (body above). Reconcile secrets.LIVE_MONITOR_KEY with the server-side key. Ref #2324.
  - Verbatim runtime log line: 2026-12-16T06:52:27.7614487Z ##[error]Process completed with exit code 1.
  - The RESP variable captured <!DOCTYPE html> ... <title>One moment, please...</title> — a Cloudflare verification page, not {"ok":true}
  - The SM_ADMIN_KEY secret was checked and appears correct for the live-monitor integration, but the server may be enforcing additional rate-limiting or IP-based restrictions

**Root Cause:**
- The Trigger Spike Scan job calls curl -sS --max-time 60 "https://torontoevent.net/live-monitor/api/spike_scanner.php?action=scan&key=$SM_ADMIN_KEY"
- The server responded with a Cloudflare "One moment, please..." challenge page (HTML), indicating the request was blocked or the key/IP is not whitelisted
- This is consistent with Ref #2324 which notes the need to reconcile LIVE_MONITOR_KEY with the server-side key
- The HTML body contains no "ok":true marker, so the grep -q '"ok":true" check fails, triggering exit 1

**What was NOT done this tick:**
- Did not retry the scan with a different key or IP address
- Did not investigate whether the torontoevent.net server requires a specific API version or endpoint format
- Did not review the remaining CI-digest reds (ML Forward Test, Statistical Rigor Validation, Strategy Exploration, MySQL Stale Picks Resolver)
- Did not touch the badge-only backlog (~132 remaining)
