> **IDEA (2026-12-09)** — a git-backed, claim-based review corpus so a fleet of
> agents on Windows and Linux can review every workflow once, with evidence, without
> re-spending the same GitHub quota. Design below; scaffold in this folder.
# Design: a parallel, multi-agent, evidence-first GHA review corpus

**Status:** proposal, 2026-12-09. Extends `GHA_REVIEW_PROTOCOL.md` and
`FULL_AUDIT_APPROACH_2026-12-08.md`; does not replace them.
**Target repo (the one being reviewed):** `eltonaguiar/antigravity_review_Nov192026`
**Corpus repo (where the artifacts live):** `eltonaguiar/GHACTIONS`

---

## 0. The problem this solves

The `antigravity_review_Nov192026` repo holds a financial-prediction review with
1 GitHub Actions workflow (`pages.yml` — Deploy GitHub Pages). This corpus captures
its workflow metadata, run evidence, and review state so agents can audit it without
re-pulling logs or re-deriving the same facts.

## 1. Layout

```
eltonaguiar/antigravity_review_Nov192026/     <- folder named after the target repo
  readme.txt              # the repo URL + how to use this tree + last full refresh
  INDEX.md                # human list, grouped by category
  INDEX.json              # same, machine-readable (see §3.1)
  WORKFLOWS/
    pages/                # slug = workflow file name without .yml
      meta.json           # path, name, triggers, cron(s), permissions, actions, size, sha
      latest/
        run-<run_id>.json # run + jobs + steps, conclusions, timings, attempt, event, branch
        run-<run_id>.log  # extracted log, redacted, bounded (see §5)
        workflow.yml      # the exact file at that run's head sha
        REVIEW.md         # verdict + findings, every claim cites a log line (see §4)
      older/
        run-<run_id>.log.zst   # at most one older run
        CHANGELOG.md           # workflow file diffs between captured versions
      ISSUES.md           # defects, linked PRs, fix status
  PRS/
    PR-<n>/
      meta.json           # number, title, author, head/base sha, state, mergeable
      body.md
      checks.json         # every check: name, conclusion, details_url
      REVIEW.md           # what it fixes, does it verify, what it risks
  CLAIMS/
    pages.json            # one file per workflow: the lock (see §2)
  _state/
    api-budget.json       # per-host: remaining, reset_at, last_call
    coverage.json         # reviewed / left / stale / never-ran counters
    events.log            # append-only: ts, agent, host, action, slug, run_id
  _templates/
    REVIEW.md             # the form every review fills
    CLAIM.json
```

## 2. Coordination: claims, leases, and who may write

### 2.1 The claim file

`CLAIMS/<slug>.json`:

```json
{
  "schema": "gha-claim/v1",
  "workflow": "<slug>",
  "file": "<workflow file name>",
  "agent": "<provider-model-slug>",
  "host": "<hostname>",
  "os": "windows|linux",
  "role": "collector|reviewer",
  "started_at": "<ISO timestamp>",
  "heartbeat_at": "<ISO timestamp>",
  "lease_minutes": 45,
  "run_ids": [],
  "status": "in_progress|done|abandoned",
  "taken_over_from": null
}
```

### 2.2 Rules
- **One writer per workflow.** To work on a slug you must create its claim file first;
  readers never need a claim.
- **Lease, not lock.** `heartbeat_at` must be refreshed at least every 15 min. A claim is
  *stale* when `now - heartbeat_at > lease_minutes`; anyone may then take it over.
- **Optimistic concurrency through git.** `git pull --rebase` → write claim → commit →
  push. If the push loses, another agent claimed it first: re-read, do not force.
- **Two roles, different writes.** A *collector* writes `latest/` evidence (API spend).
  A *reviewer* writes `REVIEW.md` (judgement).
- **Completion** writes `status: done` into the claim. The claim file stays as history.

## 3. INDEX schema (§3.1)
See `INDEX.json` for the machine-readable form. Fields: `schema`, `repo`, `repo_url`,
`derived_from`, `counts` (scheduled/dispatch/residue/main), `verdicts`, `quadrants`,
`event_types`, `cost_totals`, `workflows` (array of per-workflow objects matching
`WORKFLOWS/*/meta.json`).

## 4. Verdict rubric (§4)
| Verdict | Requires |
|---|---|
| GREEN_VERIFIED | run success AND real side effect AND no masked failure |
| SILENT_FAILURE | job green, step failed / artefact missing |
| RED | log shows a real failure |
| COST_DEFECT | passes but burns avoidable minutes |
| SKIPPED | conditions not met — not a pass |
| NEVER_RAN / STALE | no recent run in window |
| BY_DESIGN | reusable workflow_call / intentional non-run |
| UNVERIFIABLE | log expired (API 410); cannot confirm |

## 5. Log redaction (§5)
Replace known secrets → strip token@ / key= / Bearer / password= → run gitleaks detect
--no-git on staged files → refuse commit on finding. Unredactable log = hash + summary only.
