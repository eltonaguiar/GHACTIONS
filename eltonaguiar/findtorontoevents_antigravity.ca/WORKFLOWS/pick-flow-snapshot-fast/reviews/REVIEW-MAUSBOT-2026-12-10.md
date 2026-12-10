# Pick Flow Snapshot (Fast) review — 2026-12-10

Review-only documentation; no workflow or production changes.

## Verdict

The workflow is **disabled manually**, not active as the tracker claims. Its last run is historical and does not validate the current workflow. Current code has a potential false-success path in the gate simulation; no such failure was observed in the last run or in the current snapshot.

## Evidence

- GitHub workflow API id `282539525`: `disabled_manually`, updated 2026-11-26 20:24:59 UTC. The workflow is manual-dispatch only; no schedule is defined. Current workflow blob `193850b5bdecfdcfe70f85b69f79e488652e4cef`.
- Latest run [45783312535](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45783312535) completed successfully on 2026-11-26, event `workflow_dispatch`, head `d0fd73b6fdaa6249c8ced048a6006f7c2f43c51f`, job `139783817711`. The run checked out a different main commit (`dbe2c8ad...`), as shown in its log lines 199–203. `gh run view --log` line numbers in this review refer to the full 344-line output.
- Log lines 243–261 report the snapshot period and actual gate results: 27 crypto picks, two passed and zero errors; 53 equity picks, 45 passed and zero errors. Lines 292–310 show a first push rejection and successful second push, contrary to the earlier review's blanket assertion that there was no failure marker. The retry recovered in that run.
- Current `reports/pick_flow_snapshot.json` shows crypto 577 sampled, 265 passed, zero errors; equity 179 sampled, 107 passed, zero errors. The last file commit at review time was `2e46b4f79a5cbf1b75597d8ce9bd412b62590bd5` on 2026-12-10 09:29:50 UTC, by an audit-dashboard refresh, not this disabled workflow. This file therefore does not demonstrate a recent run of this workflow.
- Current [`tools/pick_flow_snapshot.py`](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/006e2e71a66d9d8e26c1dc66374c5ebfec1b152c/tools/pick_flow_snapshot.py#L166-L184) blob `e5981fe8f66d247df81034288eb00c50b0688e31`: an exception in the gate increments `hf_errors` but counts that pick as passed and possibly a confidence-qualified candidate. Query exceptions produce an error object (lines 210–216 and 221–265); the JSON is written before the console summary (lines 332–337), and no failure exit is set for those cases (lines 347–389). Thus the workflow can report success and publish misleading or incomplete diagnostic data when simulation fails. This is a code-path risk, not an observed failure of the historical run.
- The [current workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/006e2e71a66d9d8e26c1dc66374c5ebfec1b152c/.github/workflows/pick-flow-snapshot-fast.yml#L18-L21) always checks out main. Its [commit helper](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/006e2e71a66d9d8e26c1dc66374c5ebfec1b152c/.github/scripts/safe_commit_push.sh#L62-L71) instead targets the dispatch branch by default. A branch dispatch may therefore publish a snapshot generated from main onto that branch, not main. This is a source/destination mismatch risk, not an observed branch-dispatch incident.

## Actionable follow-up

Correct the tracker classification to disabled, if maintaining inventory metadata. If the workflow is re-enabled, make gate errors explicit failures or mark output incomplete and never count errored picks as passed; align checkout and publication branches with the intended deployment target. Add focused tests for gate exceptions, query failures and branch dispatch. No cache finding is supported by this run; dependency installation took approximately one second (log lines 216–227), so caching is not a priority on this evidence.
