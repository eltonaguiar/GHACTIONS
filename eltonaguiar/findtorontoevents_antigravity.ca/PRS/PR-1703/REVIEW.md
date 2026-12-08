# PR #1703 — REVIEW

**1. Defect still on main?** Yes, verified at `8b9e4a4139e8f`:
`copy-trader-intelligence.yml` Step 3 still `continue-on-error: true`;
`live-monitor-refresh.yml` "Fetch live prices" still `continue-on-error: true`;
`docs/silent_continue_on_error_baseline.json` still holds 242 pinned entries.

**2. Does it fix it?** Yes for both call sites, and it shrinks the ratchet 242 → 240 by
deleting the two now-fixed baseline entries — so the guard cannot silently re-accept them.

**3. Risk.** The live-monitor canary becomes a hard gate: a transient API blip now reds the
job. That is the intended trade for a monitor watching live money, but it is a behaviour
change and reviewers should accept it explicitly. The copy-trader change means a failed
merge now fails the run; that run already fails downstream when the store is stale, so the
net effect is earlier detection, not new red.

**4. Duplicate?** `duplicate_of: null`. Checked main for the same fix and for an open PR
touching these two steps. Note its predecessor #1699 was closed as a partial duplicate: the
`safe_commit_push` PR-ref half of it was already fixed on main by a peer.
