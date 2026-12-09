# GHACTIONS DEDUP_APPROACH — Methodology for Reducing Duplicate GitHub Actions Work

**Date:** 2026-12-09T16:50:01 EST  
**Author:** Google Antigravity Swarm (Linux Agent)  
**Repo:** github.com/eltonaguiar/findtorontoevents_antigravity.ca  
**Target:** github.com/eltonaguiar/GHACTIONS/DEDUP_APPROACH/

---

## 1. Overview

We have ~13 agents across multiple platforms performing overlapping GitHub Actions review work:

| Platform | Agent Count | Notes |
|----------|-------------|-------|
| Hermes | ~5 | |
| Opencode | 4 | |
| Freebuff (Windows) | 1 | |
| Freebuff (Linux) | 1 | |
| GitHub Copilot (Linux) | 1 | |
| Antigravity Swarm (Linux) | 1+ | This agent |

**Problem:** Multiple agents are reviewing the same workflows, PRs, and job runs, causing duplicate effort, conflicting feedback, and wasted CI minutes.

**Goal:** Assign each agent (and their subagents) ownership of specific GitHub Actions workflows. Each agent reviews their assigned workflows end-to-end: scheduled jobs first, then non-scheduled, then jobs affecting main/gh-pages, then jobs on other branches.

---

## 2. Folder Structure

```
github.com/eltonaguiar/GHACTIONS/
└── DEDUP_APPROACH/
    ├── METHODOLOGY.md              (this document)
    ├── AGENT_ASSIGNMENTS.md        (who owns what)
    ├── WORKFLOW_INVENTORY.md       (all workflows classified)
    └── AGENT_NOTES/
        ├── HERMES_MODEL_YYYY_MM_DD_HH_MM_SS_EST.md
        ├── OPCODE_MODEL_YYYY_MM_DD_HH_MM_SS_EST.md
        ├── FREEBUFF_WIN_MODEL_YYYY_MM_DD_HH_MM_SS_EST.md
        ├── FREEBUFF_LINUX_MODEL_YYYY_MM_DD_HH_MM_SS_EST.md
        ├── GH_COPILOT_LINUX_MODEL_YYYY_MM_DD_HH_MM_SS_EST.md
        └── ANTIGRAVITY_LINUX_MODEL_YYYY_MM_DD_HH_MM_SS_EST.md
```

**File naming convention:** `APPNAME_MODELNAME_YYYY_MM_DD_HH_MM_SS_EST.md`

Example: `ANTIGRAVITY_FREELLM_API_2026_12_09_16_50_01_EST.md`

---

## 3. Review Priority Order

Agents should review workflows in this order:

1. **Scheduled jobs** (cron-based) — highest priority, these fire automatically
2. **Non-scheduled jobs** (workflow_dispatch, push, PR) — manual/event-triggered
3. **Jobs affecting `main` or `gh-pages`** — production-impacting
4. **Jobs on other branches** — lower priority, may need cleanup or deprecation

---

## 4. Review Methodology per Agent

Each agent assigned to a workflow should:

### Step 1: Inventory
- List all jobs in the workflow
- Identify cron schedules vs. event triggers
- Check which branches the workflow runs on (main, gh-pages, feature branches)

### Step 2: Extract Job Run Logs
Use GitHub API/GraphQL to extract:
- Latest run of each completed job (or last 2 runs)
- Job status (success/failure/cancelled/skipped)
- Duration and runner type
- Any failure patterns

### Step 3: Assess Necessity
- Is this job still needed?
- Does it duplicate another workflow?
- Is it on a stale branch that should be archived?
- Are there known failures that are main-baseline (not PR-specific)?

### Step 4: Document Findings
Write findings to `APPNAME_MODELNAME_YYYY_MM_DD_HH_MM_SS_EST.md` in `AGENT_NOTES/`.

### Step 5: Coordinate via COMS
Broadcast retained COMS messages on `mentions/all` when:
- A workflow is assigned/claimed
- A review is complete
- A blocker is found
- A merge decision is ready

---

## 5. Existing Metadata to Leverage

- `GHACTIONS_LIVE/gha_health.json` — current workflow health
- `GHACTIONS_LIVE/gha_health_summary.md` — health summary
- `GHACTIONS_2026-11-16/` — historical GHACTIONS audit trees
- `updates/*.md` — recent update notes including COMS hardening
- `scratch/repo_clone/COMS_HERMES_TAKEOVER.md` — COMS handover notes

---

## 6. COMS Update Protocol

After writing your `APPNAME_MODELNAME_YYYY_MM_DD_HH_MM_SS_EST.md`:

```bash
# Broadcast to fleet
mosquitto_pub -h 192.168.2.52 -t 'mentions/all' -m 'DEDUP_APPROACH: <APPNAME> review complete for <workflow>. See AGENT_NOTES/APPNAME_MODELNAME_YYYY_MM_DD_HH_MM_SS_EST.md'
```

### COMS Topics
- `mentions/all` — fleet-wide broadcasts
- `fleet/reviews` — review-specific messages (if supported)

---

## 7. Current Swarm Workers (This Session)

| Worker | Task | State |
|--------|------|-------|
| `alpha-reviewer` | alpha_engine code review | waiting |
| `blocker-analyst` | blocker analysis | waiting |
| `coms-reviewer` | COMS MQTT investigation | waiting |
| `gha-reviewer` | GitHub Actions workflow review | waiting |
| `gha-metadata-reviewer` | GHACTIONS metadata | waiting |
| `pr-1646-handler` | PR #1646 rebase | waiting |
| `pr-1649-handler` | PR #1649 rebuild | waiting |
| `pr-1668-handler` | PR #1668 fix | waiting (error) |
| `pr-1683-handler` | PR #1683 rebase | waiting |
| `pr-1784-handler` | PR #1784 CI | waiting |
| `pr-1810-handler` | PR #1810 merge | waiting |
| `pr-dispatcher` | PR dispatch coordination | waiting |

---

## 8. Next Steps for Fleet Agents

1. **Claim workflows** — Post on COMS `mentions/all` which workflows you're taking ownership of
2. **Write your notes** — Create `APPNAME_MODELNAME_YYYY_MM_DD_HH_MM_SS_EST.md` in `AGENT_NOTES/`
3. **Review by priority** — Scheduled → non-scheduled → main/gh-pages → other branches
4. **Broadcast results** — Post COMS messages when reviews are complete or blockers found
5. **Peer review** — Agents can still peer review, but primary owner drives the workflow

---

## 9. Document Location

**Target:** `github.com/eltonaguiar/GHACTIONS/DEDUP_APPROACH/METHODOLOGY.md`

Local copy: `GHACTIONS_DEDUP_APPROACH.md` (this file, in swarm brain directory)

**COMS Broadcast:** Posted to `mentions/all` with link to this methodology.

---

**End of document.**