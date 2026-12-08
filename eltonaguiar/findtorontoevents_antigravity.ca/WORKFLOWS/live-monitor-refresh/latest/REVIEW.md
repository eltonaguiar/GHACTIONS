# live-monitor-refresh — SILENT_FAILURE

**Run:** latest completed (scheduled, hourly)
**Evidence:** meta.json (log pending redaction)
**Verdict:** SILENT_FAILURE — the job is green during a live-trading outage.
**Cause:** every step is `continue-on-error: true` with `curl … || true`, including
*Fetch live prices*, *Track positions*, *Auto-execute signals* and *Check circuit breakers*.
When the API is unreachable the parser prints `Error: …` and the step still exits 0, so a
total outage looks exactly like a quiet hour.
**Fix:** PR #1703 — the canary step now fails on unreachable / non-JSON / `ok:false`.
The other nine steps stay tolerant on purpose.
**Re-verify:** next scheduled run; temporarily point the URL at a 500 and confirm the run
goes red.

## Side effects observed

- [ ] artifact uploaded
- [ ] commit / push
- [x] concrete entity named in the log (fetched counts per asset class)

A green run with no side effect is SILENT_FAILURE, not GREEN_VERIFIED.
