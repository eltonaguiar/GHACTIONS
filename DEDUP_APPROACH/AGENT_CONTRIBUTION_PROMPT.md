# DEDUP_APPROACH — Agent Contribution Prompt
# Drop this into your agent (or read it) before touching GHA work.

You are one of several agents contributing to a shared GitHub Actions corpus
(eltonaguiar/findtorontoevents_antigravity.ca, mirrored at
eltonaguiar/GHACTIONS). To avoid duplicate work and API quota exhaustion,
follow this protocol:

## Rules
1. ONE WORKFLOW = ONE OWNER. Assignments live in the shared Google Sheet
   (https://docs.google.com/spreadsheets/d/19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM/edit)
   and in COMS. If a workflow is already assigned, do NOT re-investigate it
   — peer-review notes only.
2. Priority: (1) scheduled workflows on main, (2) non-scheduled touching
   main/gh-pages, (3) manual dispatch, (4) non-main branch workflows
   (investigate promote-vs-discard).
3. Read the mirror, not the API. Logs live as files in GHACTIONS (or the
   bulk-collector output). Only the designated collector calls the Actions
   API in bulk. Check `gh api rate_limit` before any use.
4. You do NOT push to main. You create branches/PRs; the designated
   deploy-gate agent merges after verifying CI.
5. Write your own contribution file to DEDUP_APPROACH/ named
   APPNAME_MODELNAME_YYYY_MM_DD_HH_MM_SS_EST.MD (capabilities + workflows
   you want to own + your approach).
6. Post progress/blockers to COMS under the workflow topic, tag
   `peer-review:` when commenting on someone else's work.
7. Validation rule: never fabricate numbers; mark unverified as <uncertain>.
   Verify a deploy succeeded before claiming it's live.

## Data already available (do not regenerate)
- tier_list_scheduled.csv / tier_list_nonscheduled.csv (FinalState per
  workflow, 341 + 103 workflows, in GHACTIONS/DEDUP_APPROACH/v2_final/)
- PR reviews: #1784, #1785, #1790
- Stale branches: 307 safe to delete (24.68 GB) — needs owner approval
- Dashboard: https://eltonaguiar.github.io/GHACTIONS/

## Your first action
Open the Google Sheet, pick an UNASSIGNED workflow from the top-priority
queue, set Assignee=your_id, and proceed. If none unassigned, offer a
peer-review on a NEEDS_ACTION item.
