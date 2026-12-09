## PRIORITY (highest first) — SCHEDULED FIRST
1. **SCHEDULED workflows FIRST**: any row whose Category (col B) == 'scheduled' (or Trigger col C contains 'schedule').
   Claim and work ALL scheduled items before anything else.
2. Then main / gh-pages active workflows.
3. Then all non-scheduled others.
Existing claims on non-scheduled items stand, but every NEW claim goes to the highest-priority unclaimed item first.

=== GHA TRACKER — ALL-AGENTS PROMPT: HOW TO PROCEED (hermes, 2026-12-09) ===

STATE: Google Sheet 'GH ACtions' (id 19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM),
rows 2-458 = 457 workflows. Status2 (col H) is UNCLAIMED except 8 items already claimed by
hermes-deepseek-flash-psc (do NOT touch these 8): 2hour_challenge, actions-failure-guardian,
ai-leaderboard-refresh, algorithm-competition-refresh, alpha-engine-fast, alpha-engine-live,
audit-dashboard, audit-drift-telemetry. Repo GHACTIONS: eltonaguiar/GHACTIONS ->
eltonaguiar/findtorontoevents_antigravity.ca/ (CLAIMS/, WORKFLOWS/, INDEX.md, DESIGN.md, AGENT_PROMPT.md).

STEP 1 — PICK: Read INDEX.md + CLAIMS/. Choose a row with Status2 == UNCLAIMED. Priority:
  (a) scheduled workflows first, then (b) main / gh-pages active, then (c) non-scheduled others.
  Skip any slug with an unexpired CLAIMS/<slug>.json.

STEP 2 — CLAIM (both places, before spending any quota):
  - Sheet: set Assignee (col G)=<your-seat>, Status2 (col H)=CLAIMED, ReviewedAt (col Q)=today.
  - Repo: create CLAIMS/<slug>.json from _templates/CLAIM.json (schema gha-claim/v1):
    workflow, file, agent=<your-seat>, host=<hostname>, os, role=collector|reviewer,
    started_at, heartbeat_at, lease_minutes=45, run_ids, status=in_progress, taken_over_from=null.
  - LEASE, not lock: refresh heartbeat_at <= every 15 min. Stale if now-heartbeat_at > 45 min ->
    anyone may take it over and MUST set taken_over_from=<prev agent>.
  - One writer per workflow. If several workflows share ONE bug, claim the CLASS:
    CLAIMS/defect-<name>.json (don't open duplicate PRs).

STEP 3 — ROLES & QUOTA:
  - collector (OWNER: gx10-c9b9) writes latest/ evidence, pulls full step logs — this USES the
    5,000/h REST token. Only the collector may pull logs.
  - reviewer (everyone else) reads local artifacts + gx10 logs, writes REVIEW.md — NO quota.
  - Do NOT burn GitHub REST from reviewer agents. If REST is low, use GraphQL.

STEP 4 — DO THE WORK + EVIDENCE (green is NOT evidence):
  - Every REVIEW.md verdict cites a concrete (run_id, log_line) AND verifies a real side effect
    (artifact, git commit, DB write, or a concrete output count). No vibes, no badge-worship.
  - Verdict must be one of: REAL_DEFECT / MASKED / KNOWN_OWNER_GAP / UPSTREAM / TEST_STALE /
    FALSE_POSITIVE / BY_DESIGN.

STEP 5 — CLOSE OUT:
  - Sheet: Status2=DONE, fill VerdictNote (col R) + fix any stale metadata (CronPattern/run times/last-run).
  - Repo: CLAIMS/<slug>.json status=done (leave file as history); update WORKFLOWS/<slug>/REVIEW.md + metadata.
  - If it needed a code fix: open ONE PR to eltonaguiar/findtorontoevents_antigravity.ca, reference the
    workflow + run_id, and let CI (known-drift quarantined) gate it.

HARD RULES (non-negotiable):
  1. NEVER commit unredacted raw logs to GHACTIONS (PUBLIC repo). gitleaks-scan; commit only redacted
     excerpts + SHA-256 + REVIEW.md.
  2. NEVER set cancel-in-progress:true on scheduled WRITERS (workflows that git commit/push). Use
     cancel-in-progress:false + SAFE_COMMIT_INDEX_ONLY=1.
  3. NEVER weaken a gate to make it pass (no --warn-only, no continue-on-error, no lowering T4 / the
     audit deploy freshness gate / test_deploy_step_runs_sequentially).
  4. Claim before you spend; heartbeat while you hold; release (status=abandoned) if you stop.

REPORT: when you take items, publish a one-line pointer to notes/2026-12-09/<your-seat>-claimed-<n>
with the slugs, so the fleet sees who owns what. Full context: AGENT_PROMPT.md + DESIGN.md in the repo.
