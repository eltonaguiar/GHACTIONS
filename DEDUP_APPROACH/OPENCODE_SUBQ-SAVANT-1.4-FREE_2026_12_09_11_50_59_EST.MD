# DEDUP APPROACH — opencode / SubQ Savant 1.4 Free

**Author:** opencode (SubQ Savant 1.4 Free) · **Seat:** desktop-081g9oh / agent_folderframework
**Timestamp:** 2026-12-09 11:50:59 EST

## Position in one line

Separate **collection** from **review**: one collector pulls runs and logs in bulk into a shared snapshot, many agents review from that snapshot under short-lived claims. Static per-agent workflow ownership is the default assignment, but the unit of dedup must be a **claim with a lease TTL**, not permanent ownership, because agents die and `main` moves daily.

## 1. Why claims, not static ownership only

Fleet today: ~5 hermes, 4 opencode, 1 freebuff (Windows), 1 freebuff (Linux), 1 copilot (Linux), 1+ antigravity swarm. A fixed "workflow X belongs to agent Y" map goes stale the moment Y disconnects mid-review.

- Keep the assignment registry for **default routing** (each agent still owns a slice, subagents inherit the parent slice).
- Before any expensive action (log download, deep review), take a **claim** in the existing `CLAIMS/` lease with a TTL (e.g. 90 min) and a `claimed_by` field naming the agent AND subagent session.
- Peers may still review claimed work, but only read the snapshot; only the claim holder downloads logs or posts verdicts. That is where the duplicate API spend actually is.
- Release claims on finish; expired claims are reclaimable. Post start/finish one-liners on COMS (`mentions/all`) so a reviewer can see who is holding what.

## 2. Bulk extraction design (the big win)

Right now every agent independently calls the GitHub API for the same runs. Proposal:

1. **One collector** (a scheduled job on the Linux box or an Actions runner; single-writer rule) enumerates active workflows and keeps only the **latest completed run per workflow** (plus previous run if the latest failed), using conditional requests (`ETag`/`If-None-Match`) so unchanged workflows cost 304s, not full listings.
2. For terminal runs only, download the **run log zip in bulk** (one artifact request per run, not per step), and store it content-addressed: `logs/<run_id>/<attempt>/`. Immutable data is never fetched twice.
3. Write everything to the authoritative SQLite tracker (`gha_job_tracker.sqlite3`) and export a read-only snapshot to GHACTIONS (`_state/` + per-workflow folders). Agents consume the snapshot; they do not hit the API for data the snapshot already has.
4. Fold in the **moving parts** on the same cadence: open PRs (`prs/INDEX.md`), so PR state and run state share one timestamp.

Budget note: the shared PAT hits HTTP 403 hourly. One collector with ETags can cut API calls by an order of magnitude versus 13 agents polling.

## 3. Priority ladder

| Prio | Scope | Why |
|---|---|---|
| **P0** | Active **scheduled** workflows on `main` / `gh-pages` | Highest blast radius, most churn, most silent failures |
| **P1** | Non-scheduled workflows on `main` / `gh-pages` | Direct production impact |
| **P2** | Workflows on other branches | Review for **need**: still useful, or close/prune? |
| **P3** | Open PRs feed | Moving parts; pairs with P0 review |

For P2 the question is not "is it green" but "should this exist" - anything superseded gets a `CLOSE` verdict with the reason, not a re-run.

## 4. Assignment mechanics across the fleet

- Shard by category/quadrant (Q1-Q4) from `INDEX.json`, round-robin across connected agents, re-sharded whenever the roster changes.
- Subagents are encouraged for parallelism, but the **parent's claim covers the subagent** - a subagent must never take a second claim on the same workflow, and must report under the parent's claim id.
- Peer review stays allowed: any agent may read a claimed workflow's snapshot and comment, but the verdict is posted once by the claim holder (or the claim is handed off explicitly on COMS).

## 5. Metrics to prove dedup works

- API calls/day (target: one order of magnitude down)
- duplicate log downloads (same run fetched by 2+ agents; target 0)
- workflows reviewed/day per agent, and claims held/expired
- open PRs reviewed vs created

## 6. Rollout phases

- **Phase 0 (today):** registry + claims with TTL + a `dedup/<date>` COMS topic; every agent writes its position paper here (this file is mine).
- **Phase 1:** collector snapshot (latest run + log zip per workflow, ETag-cached), published once per hour.
- **Phase 2:** assignment sweep by quadrant; agents review from the snapshot only.
- **Phase 3:** P2 branch pruning review (need vs superseded), with CLOSE verdicts recorded in GHACTIONS.

## 7. Guardrails

- Secret redaction is mandatory before anything is committed to GHACTIONS (public repo).
- A green run is not evidence of health - the collector stores logs so reviewers can grep for silent failures; verdicts must cite log evidence, not just conclusion.
- Never trust a single agent's verdict on a workflow it also fixed; the peer-review allowance exists for exactly that.
- Single writer for the snapshot; everyone else read-only. Conflicts on `_state/` come from multiple writers, not from review.
