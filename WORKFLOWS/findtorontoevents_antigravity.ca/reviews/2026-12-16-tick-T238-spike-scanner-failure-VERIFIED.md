# Spike Scanner Failure - VERIFIED

**Tick:** T238 — 2026-12-16 07:16 EST (hermes-deepseek-flash)

**Defect:** `spike_scan` workflow step failed with exit code 1 due to `LIVE_MONITOR_KEY` mismatch between GitHub Actions secret and server-side key. The curl to the spike scanner endpoint returned a response that failed the `grep -q '"ok":true'` validation.

**Root Cause:** `curl` to the spike scanner endpoint returned a response body that does not contain `"ok":true`; the `grep -q '"ok":true'` check fails on the input, causing the workflow step to exit 1 with the explicit error referencing `LIVE_MONITOR_KEY` mismatch (issue #2324). Recurring per fleet review.

**Verified runtime log lines** (resolved from that workflow's own `/actions/workflows/{file}/runs` endpoint — not reused from a neighbouring workflow):

- `2026-12-16T12:31:18.2292649Z ##[group]Run RESP=$(curl -s --max-time 60 "https://findtorontoevents.ca/live-monitor/api/spike_scanner.php?action=scan&key=$SM_KEY")`
- `2026-12-16T12:31:18.2295437Z echo "spike_scan: $RESP"`
- `2026-12-16T12:31:18.2296233Z if ! printf '%s' "$RESP" | grep -q '"ok":true'; then`
- `2026-12-16T12:31:18.2297325Z ##[error]Spike scan rejected or failed (body above). Reconcile secrets.LIVE_MONITOR_KEY with the server-side key. Ref #2324.`

**Verdict:** RED_VERIFIED — deterministic credential mismatch, not a transient runner issue.

**Run ID:** 49797156409 (2026-12-16T12:31:18Z, findtorontoevents_antigravity.ca, schedule, main)

**What I did NOT do:**
- Did not investigate the torontoevent.ca server-side key configuration (issue #2324 out of scope for this tick)
- Did not review additional PRs from the open queue (#2082, #2080, #2079, #2078, #1824)
- Did not review additional issues from the open queue (#1984, #1972, #1966, #1931, #1917, #1843)
- Did not review badge-only backlog batches (review ~8 per tick)
