# Live Monitor deployment review - 2026-12-10

**Verdict: needs attention.** The latest completed run succeeded while an endpoint it checked returned HTTP 500. The secondary deployment also permits individual upload failures to leave the job green. This is a review only; no workflow fix was made.

## Run metadata

- Workflow: `torontoevent-deploy-live-monitor.yml`; active, triggered by push to relevant main-branch paths or manual dispatch.
- Latest completed run: [48317578356](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48317578356), attempt 1, manual dispatch on main, commit `2f766252c23fa3fb057c605cd661927d62a371be`, created 2026-12-09 13:54:39 UTC, completed 13:56:23 UTC, conclusion success. Job `deploy` (`148351041773`) and its verification step both concluded success.
- Current main inspected at `538ffa278087e9bf738949965ccd2e08da8fba51`. The relevant code also exists at the reviewed run's commit.

## Evidence and recommended fixes

1. The endpoint verifier emits a warning for every non-200 result and continues, and the fingerprint check only prints its status ([run commit, lines 279-302](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2f766252c23fa3fb057c605cd661927d62a371be/.github/workflows/torontoevent-deploy-live-monitor.yml#L279-L302)). In the successful run, the combined `gh run view --log` output has these redacted, non-secret lines:

   ```text
   570 OK https://torontoevent.net/live-monitor/api/goldmine_maintenance.php?action=status (200)
   571 OK https://torontoevent.net/live-monitor/api/spike_scanner.php?action=status (200)
   572 WARN https://torontoevent.net/live-monitor/api/goldmine_tracker.php?action=alerts (500)
   ```

   These line numbers refer to the combined CLI output for that run, not source-file line numbers. The 500 is an observed result at run time, not proof of the endpoint's present state. Retry transient errors with a bounded delay, then fail or explicitly mark degraded if a required endpoint remains unhealthy; validate response content where HTTP 200 alone is insufficient.

2. The 50webs PHP, stub and frontend upload loops turn `curl` failures into warnings and still announce completion ([lines 225-235 and 260-277](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2f766252c23fa3fb057c605cd661927d62a371be/.github/workflows/torontoevent-deploy-live-monitor.yml#L225-L277)). This is a code-path risk, not a claim that the latest run had a failed upload. Count failed uploads, finish the batch if desired, and fail the deployment if any required file failed, as the primary-host loop already does. Missing FTP credentials currently skip deployment successfully; make required-target absence explicit.

3. The run logged the missing `FREECRYPTO_API_KEY` warning in combined output lines 282 and 501; a blank value was intentionally written. Confirm the affected source remains disabled and configure a replacement before enabling it. An earlier review says rotation of exposed credentials was pending; rotation status was not independently verified here.

No raw logs or credential values were saved. Prior reviews: `REVIEW-EVIDENCE-2026-12-09T1935Z.md` and `opencode-greeting_2026-12-09.md` in this directory.
