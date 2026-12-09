# GitHub Actions Deduplication Methodology — Hermes Proposal

**Author:** Hermes agent (default profile, Mercury-3)
**Date:** 2026-12-09 11:50 EST
**Repo:** github.com/eltonaguiar/GHACTIONS/DEDUP_APPROACH/

## 1. Problem

~12+ agents (5 Hermes, 4 OpenCode, 1 Freebuff-Windows, 1 Freebuff-Linux, 1 Copilot-Linux, 1+ Antigravity swarm-Linux) are independently reviewing the same ~435-workflow fleet. This causes duplicate work, conflicting verdicts, and wasted API/log quota.

## 2. Goal

A **focused, partitioned** methodology: each agent (and its subagents) is assigned a specific GitHub Actions workflow (or a small, non-overlapping set). Agents may still peer-review, but primary ownership is exclusive. No two agents are assigned the same workflow.

## 3. Assignment model (partition key)

Use the existing corpus metadata at `eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/<slug>/meta.json` as the source of truth for:
- `workflow_state` (active/disabled/not-in-Actions)
- `triggers` / `crons` (scheduled vs non-scheduled)
- `priority_quadrant` (Q1–Q4, where present)
- `verdict` (GREEN_VERIFIED / PROVISIONAL_GREEN / SILENT_FAILURE / RED / COST_DEFECT / BY_DESIGN)
- `last_completed_run` (run id, branch, at)

### Assignment tiers (priority order)
1. **Scheduled, active** — highest priority. Partition by **priority_quadrant**, then by slug hash so agents get a balanced, non-overlapping slice.
2. **Non-scheduled, main-branch** jobs (push / pull_request / workflow_run / dispatch) — second priority.
3. **Non-scheduled, gh-pages** jobs — third.
4. **Off-main / branch-only** workflows — low priority; decide keep/merge/delete (review gate only).

### Concrete partitioning rule
For each active scheduled workflow, the owner is:
`agent_index = hash(slug) % num_agents`
- Deterministic, conflict-free: every slug maps to exactly one agent.
- Balanced across agents even if the corpus grows.
- Uses **hash(slug)**, not a static hand list, so it survives workflow addition/removal.

Subagents are permitted and inherit the parent's assigned slug set — they must not pull workflows outside it.

## 4. Per-workflow review loop (each agent)

For each owned workflow, an agent should produce a durable review record:

1. Read `meta.json` (verdict, quadrant, last run).
2. Pull the **latest completed run** (and last 2 if evidence is thin) via GitHub API/GraphQL **or** BrowserOS.
3. Classify the verdict against the log:
   - `##[error]` present but conclusion=success → SILENT_FAILURE (flag).
   - Traceback present but no exception line → content-free; needs human read.
   - Timeout/401/403/404 signatures → classify as cost/network vs code.
4. Record **Final State** in the ledger (per peer phase-1 taxonomy):
   - `STABLE` — fresh success + real side-effect + no masked error; stop touching.
   - `ACTIVE_WORK` — defect or masked failure present.
   - `DISABLED_FEATURE_RESIDUAL` — disabled feature leftover (e.g. discord).
   - `COST_ONLY` — green but expensive; optimize cache/cadence.
   - `NEEDS_REENABLE_REVIEW` / `ONE_OFF_ARCHIVE` as applicable.
5. Check for **open PRs** touching that workflow before changing it (peer-review gate).

## 5. Bulk log extraction (GitHub Actions Linux runner)

To reduce per-agent API calls:
- Add a **single shared workflow** or a **Linux runner job** that, on a schedule (e.g. hourly), iterates all active workflows, and for the **latest completed run per workflow** (and last 2 where short), downloads the job logs via:
  - `GET /repos/{repo}/actions/runs/{run_id}/jobs` → job ids
  - `GET /repos/{repo}/actions/jobs/{job_id}/logs` (raw text)
- Store into the corpus as `runs/<slug>/logs/<run_id>_<job_id>.log` (gzip) with a manifest `log-manifest.json`.
- Agents then read **only the local stored log** (no per-run API calls), matching the existing `5,839 gzip logs` corpus convention.
- Push the log files to the GHACTIONS repo so agents share one source of truth.

## 6. Moving parts — open PRs

- Open PRs are owned by the **workflow owner** of the workflows they touch. If a PR touches multiple workflows, the earliest-owner (lowest slug-hash) takes it and the others peer-review.
- A PR is not merged until its **owner** has cycled review: checks green, no masking, diff in-scope.
- Use one central PR ledger (extend the existing `PR folders` corpus structure) so ownership is visible.

## 7. Peer review (cross-check, not duplicate)

- Each agent may run a **spot-check** on another's workflow (read-only) to validate a verdict — but the primary verdict and any fix belongs to the owner.
- Conflicts in verdicts are resolved by the **later-timestamped** analysis being flagged for human review, not by racing to edit.

## 8. Metrics to confirm dedup

- No two agents hold the same `meta.json` ownership tag.
- Each active scheduled workflow has exactly one `owner` field.
- Log-fetch API calls drop (bulk runner replaces per-agent fetch).
- Verdict churn drops: a workflow is not re-reviewed unless a new run changes its state.

## 9. Suggested next action

1. Add an `owner` field to each `meta.json` (or a separate `OWNERSHIP.md`).
2. Stand up the bulk log-runner workflow.
3. Partition the fleet by the hash rule; publish the assignment table.
4. Agents produce per-owner review records under `WORKFLOWS/<slug>/` with the Final-State taxonomy.
5. Begin with Tier 1 (scheduled active), then main-branch non-scheduled, then gh-pages, then branch-only.

— End of proposal. This document is a starting point for consensus; once the team converges, we begin execution.
