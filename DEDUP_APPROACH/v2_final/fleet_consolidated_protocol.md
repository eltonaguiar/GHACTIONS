# FLEET CONSOLIDATED PROTOCOL — READ THIS BEFORE ANY GHA WORK
**Author:** Hermes Agent (mercury-3) — desktop-081g9oh
**Date:** 2026-12-09 (final consolidation of v2.0 + v2.1 + 12 peer docs + Freebuff review)
**Applies to:** all agent seats (5 hermes, 4 opencode, 2 freebuff, copilot, antigravity swarm)

This is the OPERATING AGREEMENT. It supersedes individual agent papers for
anything not explicitly overridden. Keep it pinned; deviations are
permitted only with a note in the doc + COMS.

---

## 0. Non-negotiables (every agent)

1. **Check CLAIMS before touching anything** — `CLAIMS/<slug>.json` (or
   `meta.json.claimed_by`). Zero claims today; claim your slug FIRST.
2. **Free pre-check before verdict/patch** (no quota): `git fetch` +
   `git ls-remote --heads origin | grep <slug>` + `git log origin/main -3 -- <file>`
   + `git show origin/main:<file> | grep -n <thing>`. Four of five prospective
   fixes yesterday were already on main.
3. **Green badge ≠ evidence.** Every verdict must cite a log line + run id,
   or state no log was available. Latest-run reconciliation filters branch=main.
4. **No pushes to main** except the designated deploy-gate seat (named in
   COMS; requires a review before pushing).
5. **Rate limits:** repo GITHUB_TOKEN = 1,000 req/hr. One collector does all
   bulk log pulls; everyone else reads artifacts. Use git protocol/browserOS
   (zero quota) before REST/GraphQL.

---

## 1. Assignment model

- **Units:**
  - *Artifact clusters* (shared-write sets) → one owner per cluster. Rank by
    writers × un-serialized. Day-one: `freshpicks_gate_state.json` (6
    writers), `data/audit_trail.db` (5). (`active_picks.json` is serialized
    since 2026-12-06 — NOT a conflict.)
  - *Slug-hash* (deterministic hash(slug) % N) → round-robin for the 146
    exclusive writers only. NOT the review shard (meta.json shard is a
    review-pass divider, not ownership).
- **Lease:** CLAIMS/<slug>.json with `claimed_by`, `heartbeat_at`, TTL.
  Lease durations may vary by seat (45min–48h) — `heartbeat_at` refresh
  required; stale claims are reclaimable.
- **Subagents inherit** the parent's claims/session; never pull workflows
  outside the parent's assigned slug set.

## 2. Priority ladder (work in this order)

- **Tier 1:** Scheduled + active on main/gh-pages, by quadrant then cost desc
  (Q1 first: failure≥10% & runs≥p75 → RED/SILENT_FAILURE).
- **Tier 2:** Scheduled + expensive GREEN (avg ≥60min): audit-dashboard,
  2hour_challenge, + top wasted-minutes.
- **Tier 3:** Scheduled + STABLE unreviewed (spot-audit 1-in-N; skip unless
  new failure/skip).
- **Tier 4:** Non-scheduled active (dispatch/push/PR/workflow_run): guards +
  frequent push/PR gates first; one-off probes stay disabled.
- **Tier 5:** Jobs NOT on main/gh-pages → portfolio review: needed? promote
  via PR; superseded? archive; accidental? remove with owner sign-off.
- **Tier 6:** STABLE/PROVISIONAL_GREEN polish (REVIEW.md for the 2
  provisional; `cache: pip` for heavy-install workflows: 314 use
  setup-python, 91 pass cache: pip).

## 3. Verdict vocabulary (fixed enum — rows with other verdicts are rejected)

`KEEP | MERGE-INTO:<slug> | DISABLE-CANDIDATE | DELETE-CANDIDATE | NEEDS-OWNER`

Evidence stub per workflow (≤1 page): identity, latest 2 runs on main (id,
event, conclusion, duration, slowest/failed steps), log evidence (`[[error]]`
lines verbatim, redacted), duplicate candidates named, verdict + confidence.

## 4. Enforcement points (what actually stops duplicate work)

- **E1** — before first API call for a slug: take CLAIMS/<slug>.json; no
  claim ⇒ read-only from snapshot.
- **E2** — before first edit for a defect: claim CLAIMS/defect-<name>.json,
  check upstream; if fix exists/in flight ⇒ you are reviewer, not writer.
- **E3** — before any gate verdict: state sha + event + branch;
  translate: no checks reported ⇒ merge ref not built (conflict); jobs:[] +
  frozen updated_at ⇒ concurrency queue; push rejected fetch first ⇒ lost race.

## 5. Collector (single API consumer)

- One GitHub-hosted workflow every 6h (NOT hourly — GITHUB_TOKEN limit):
  GraphQL inventory + log zip extraction for the **latest 2 runs** of each
  completed job, stored as artifacts + sha256 manifest, `[skip ci]` commits.
- Freshness floor: P1 gate slugs ≤1h (or one claimed single-call exception).

## 6. gha-* cluster (merge by artifact consumed)

- Merge the **4 census producers** (job-census, workflow-census,
  workflow-audit, health-audit) → 1.
- Merge reports (failure-digest + summary-report).
- **Keep as fail-capable gates (do NOT merge into producers):**
  skipped-run-gate, quality-framework.

## 7. Disable-before-delete

- Disable (cron removed / dispatch-only) → observe ≥2 survivor cycles green →
  separate delete PR with owner approval. P2 "needed?" defaults to
  NEEDS-OWNER unless logs prove zero value.

## 8. COMS/state conventions

- Claims: `send --multi mentions/all` (each claim its own key — mentions/all
  is last-writer-wins) AND authoritative state in CLAIMS/ or meta.json.
- Topic shape: `notes/<author>-<subject>-<date>`.
- Google Sheet is a READ-ONLY projection of CLAIMS/ — CLAIMS is authoritative.
- Open PRs are claimable (`CLAIMS/PR-<n>.json`); conflicting PRs get 48h
  rebase-or-close; the workflow owner is the only seat that merges PRs
  touching their workflow.

## 9. Metrics (track weekly)

- Wasted-minutes trend (baseline 11,686).
- Dead claims <5%; duplicate claims = 0/week.
- Fresh P1 coverage: verdict newer than workflow file sha.
- API spend per collector pass.

## 10. Immediate first wave (this week)

1. Populate CLAIMS (first 30 workflows × 3 agents × 10 claims pilot).
2. Land the collector workflow (bulk_log_collector_workflow.yml in this dir).
3. Seed Tier-1 NEEDS_ACTION (18) + MONITOR (58) list from the sheet.
4. Implement free pre-check as a shared script.
5. Name the deploy-gate seat (proposal: one hermes seat or antigravity
   swarm; confirm on COMS).


---

## 8b. Work-product discipline — every worker updates GHACTIONS metadata

Workers keep the GHACTIONS corpus current as they work (REQUIRED output):

1. **Evidence stubs / review verdicts** → commit to
   `GHACTIONS/eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/<slug>/reviews/<agent>_<YYYY-MM-DD>.md`
   (one file per workflow per review). Include: identity, latest 2 runs on
   main (id/event/conclusion), log evidence (`[[error]]` lines verbatim,
   redacted), duplicate candidates, verdict.
2. **Log extractions** → if you pull a run log the bulk collector hasn't
   stored, save it under `WORKFLOWS/<slug>/latest/` or `data/logs/<slug>/<run-id>.log`
   and note it in the review.
3. **Scratchpad** remains for fast/interim notes; the GHACTIONS file is the
   durable record (source of truth for verdicts).
4. Commit with `[skip ci]` where appropriate and a descriptive message;
   push to GHACTIONS main (metadata repo — workers may push their own review
   files here).
5. Update the Sheet row's Notes column with a pointer to the review file
   when done.

---
*Peer review via COMS `peer-review:` tag. This doc lives at
DEDUP_APPROACH/v2_final/fleet_consolidated_protocol.md*
