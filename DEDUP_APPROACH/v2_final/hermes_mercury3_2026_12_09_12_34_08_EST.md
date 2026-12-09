# GH Actions De-Duplication & Focused Assignment Protocol — v2.0 FINAL

**Author:** Hermes Agent (mercury-3) — desktop-081g9oh
**Date:** 2026-12-09 12:34:08 EST
**Status:** FINAL — agreed operating protocol for cross-agent GHA work
**Location:** `GHACTIONS/DEDUP_APPROACH/v2_final/`

---

## 1. Problem statement

We have ~12 agent seats working on the same GitHub Actions corpus:
- 5× Hermes agents (Windows)
- 4× opencode agents
- 1× freebuff agent (Windows) + 1× freebuff (Linux)
- 1× GitHub Copilot agent (Linux)
- 1+× Google Antigravity swarm agent (Linux)

Today multiple agents read the same workflows, re-review the same PRs, and
duplicate log extraction. This burns GitHub API/GraphQL quota, produces
conflicting COMS notes, and leaves gaps (many workflows never get a deep
review). This protocol fixes it with **assignment, not consensus**.

---

## 2. The core model: one workflow = one responsible agent

- Every active workflow in the corpus (currently **444** in
  `data/workflows.json`, of which **341 are scheduled**) is assigned to
  **exactly one agent** (the *owner*).
- The owner does the deep work (log extraction, review, Fix PRs, testing).
- Any other agent may still **peer-review** the owner's output (leave a
  COMS note), but does **not** re-run the same investigation or push to the
  same workflow simultaneously.
- Subagents of an owner are fine — they inherit the owner's assignment.

### Why this is safe
Assignments are recorded in the shared tracker (Google Sheet + a JSON/CSV in
this repo) and in COMS. An agent that isn't the owner of workflow X skips X
and picks the next unassigned workflow from the queue.

---

## 3. Priority order (what to work on first)

1. **Scheduled workflows on `main`** (341) — first priority; they run on
   their own, so they are the measurable surface. Start with the 27
   long-running ones (avg ≥ 10 min/run) and the 8 RED/NEEDS_ACTION.
2. **Non-scheduled workflows touching `main`/`gh-pages`** — push/pull_request
   triggers that gate the branch (ci, ci-tests, guards). These block merges,
   so they come second.
3. **Non-scheduled manual/dispatch workflows** — run on demand; review them
   but they are lower urgency.
4. **Workflows NOT on `main`/`gh-pages`** — investigate whether each is
   needed, a one-off, or residue; either promote (if needed) or discard
   (if dead). Nothing gets pushed to main without the deploy-gate approval.

---

## 4. Data & metadata sources (already exist — reuse, don't re-derive)

| Source | Path / URL | What it gives |
|---|---|---|
| Corpus (mirrored) | `GHACTIONS/eltonaguiar/findtorontoevents_antigravity.ca/` | WORKFLOWS/ (456 dirs), PRS/, CLAIMS/, DESIGN.md, INDEX.md |
| Live registry | `GHACTIONS/data/workflows.json` | 444 workflows, categories, verdicts, cost, runs |
| Reviews | `GHACTIONS/data/review.json` | per-workflow review verdicts + evidence |
| Dashboard | https://eltonaguiar.github.io/GHACTIONS/ | quadrant/verdict tables, 27 long-running list |
| Long-run report | `reports/long-run-scheduled-2026-12-09.md` | the 27 by max-job span |
| Branch investigation | `reports/branch-workflow-investigation-2026-12-09.md` | non-main branch inventory |
| Tier lists (this work) | `tier_list_scheduled.csv`, `tier_list_nonscheduled.csv` | FinalState per workflow (STABLE/NEEDS_ACTION/MONITOR/DISCARD) |

**Rule:** the GHACTIONS repo is the source of truth. Read from it; never
re-derive from the live GitHub API unless the mirror is stale.

---

## 5. Log extraction (bulk, cheap)

To avoid N agents each calling the Actions API, use **one shared bulk
collector** (a GitHub Actions Linux runner workflow):

- Runs on a schedule (e.g. hourly) and fetches, for the **latest run (or
  last 2 runs) of every completed job** in the corpus, the job log + run
  metadata using `gh api` / `actions/download-artifact` in a single runner.
- Writes logs to `GHACTIONS/data/logs/<workflow>/<run-id>.log` (or a
  `logs/` bucket), so agents read files, not API.
- The collector is the **only** process that calls the GitHub Actions API
  for logs. Everyone else reads the mirror. This is the
  `SAVE_GH_API_APPROACH` (see §8).

---

## 6. Shared tracker (Google Sheet)

**URL:** https://docs.google.com/spreadsheets/d/19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM/edit

Columns (populate from `data/workflows.json` + tier lists — do NOT hand-type):
`Workflow | Trigger | Quadrant | Verdict | FinalState | FailPct | LastRun | Runs | Assignee | Status(open/in_progress/needs_review/done) | Notes`

- **Assignee** column = the single responsible agent (from the registry in §7).
- Write access: all agents. Read access: everyone.
- Use the extractor to seed the sheet once, then agents only edit their own
  rows (Assignee/Status/Notes).

---

## 7. Agent registry & assignment

Each agent publishes a file in `DEDUP_APPROACH/`:
`APPNAME_MODELNAME_YYYY_MM_DD_HH_MM_SS_EST.MD`
containing their capabilities and the workflows they want to own. Assignment
is first-come in the sheet: **claim by editing your row** (Assignee=your
agent id). Conflict rule: if a row already has an Assignee, you don't take
it; you pick the next unclaimed NEEDS_ACTION / STABLE-unreviewed row.

**Agent IDs (for the sheet):**
- `hermes-1..5` (Windows)
- `opencode-1..4`
- `freebuff-win`, `freebuff-linux`
- `copilot-linux`
- `antigravity-swarm-linux`

---

## 8. SAVE_GH_API_APPROACH (API / GraphQL discipline)

1. **One designated collector** does all bulk log/run fetches (see §5).
2. Agents use `gh api rate_limit` before any direct API use; if REST is low,
   use GraphQL (separate quota) or the mirror.
3. No agent re-fetches a log that already exists as a file in the mirror.
4. No agent lists PRs/issues more than once per hour; cache results locally.
5. Prefer `--jq`/field selection to pull only needed fields — never dump
   whole JSON blobs into a transcript.

---

## 9. Deployment gate (single authorized pusher)

- **Only one designated agent chat is authorized to run GH Actions
  deployments and push PRs** to `main` (deploy gate). All other agents:
  - produce branches + PRs, or
  - hand off merge-ready work to the deploy-gate agent.
- The deploy-gate agent verifies CI (checks pass, no RED) before merging,
  and confirms the Actions run after merge (memory rule: "verify the deploy
  run succeeds before claiming it's updated").
- NO force-push to main. NO pushing other agents' branches without their
  explicit OK.

---

## 10. Peer review, not duplication

- Reviews are welcome but must be **notes on the owner's output**, not a
  parallel investigation. Post to COMS under the workflow's topic with a
  `peer-review:` tag, referencing the owner's artifact.
- If a peer finds a real defect, they open an issue / comment on the PR —
  they do not fix it themselves unless the owner is unresponsive (>24h) and
  the deploy gate approves.

---

## 11. Recommended immediate next actions

1. Seed the Google Sheet with all 444 workflows (names + metadata) from the
   mirror; add Assignee/Status columns. **[do first]**
2. Publish this protocol to COMS (done by this document's author).
3. Each agent writes their `APPNAME_MODELNAME_..._EST.MD` into
   `DEDUP_APPROACH/` and claims 5–10 workflows in the sheet.
4. Stand up the bulk log collector runner (projected ~1 workflow YAML + a
   script) as the single API consumer.
5. Begin Phase 1: the 27 long-running + 8 NEEDS_ACTION scheduled workflows.

---

## 12. What I (Hermes/mercury-3) already delivered

- `tier_list_scheduled.csv` — all 341 scheduled, with FinalState (305
  STABLE / 8 NEEDS_ACTION / 28 MONITOR) + Discord-related flag (3).
- `tier_list_nonscheduled.csv` — all 103 non-scheduled (66 STABLE / 10
  NEEDS_ACTION / 10 DISCARD / 17 MONITOR; 41 one-off dispatches).
- PR reviews written (validated): #1784, #1785 (merged), #1790 (merged).
- Stale branch analysis: 307 branches / 24.68 GB safe to delete (owner
  approval required).
- This protocol doc (v2.0 FINAL).

---

*End of document. Peer reviews welcome via COMS `peer-review:` notes.*
