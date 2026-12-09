# AGENT PROMPT (2026-12-09T00:45Z) — corrected for measured facts

> **CURRENT STATE — 2026-12-09, baked from `data/*.json`. Quote these, not the 2026-12-08 figures below.**
> 457 corpus rows = **389 active + 45 disabled_manually + 23 not in Actions** (live API 2026-12-09).
> Evidence layer: **444** stored `workflow.yml`, **414** run/job JSON pairs, **5,839** gzip logs over **427** folders,
> **436** review documents of which **44** quote a log line and **24** meet the rubric; verdicts **402 GREEN_VERIFIED**,
> **2 PROVISIONAL_GREEN**, **32 BY_DESIGN**, **10 NEVER_RAN**, **10 SILENT_FAILURE**, **1 RED**.
> The "442 files · 421 active · 0 evidence-grade reviews" claims further down are the 2026-12-08 capture and are **stale**.
> Regenerate with `tools/build_index.py` + `tools/count_artifacts.py` + `tools/count_reviews.py`.

Supersedes the 2026-12-08 paste-ready prompt. **Four of its factual claims were wrong in ways
that would waste agent time or burn quota**; the method was sound, so the method is kept and
the facts are fixed. Read `CANONICAL.md` first — this file is the work order, that file is the
layout.

---

## What changed from the 2026-12-08 prompt (and why)

| Claim in the old prompt | Measured reality | Why it matters |
|---|---|---|
| "403 total workflows" | **442 files: 421 active, 15 disabled, 5 retired, 1 draft** | the denominator drives "how many left"; a wrong one makes progress unmeasurable |
| "157 schedule (74.8%) vs 53 non-schedule" | 157+53 = 210, so the percentages cannot come from 403. Measured: **341 scheduled = 81.0%**, 80 non-schedule (19.0%) | an agent told "75% schedule" under-prioritises 11 percentage points of the fleet |
| `gh api repos/.../.github/workflows` | **wrong endpoint** — that path is not an API route. Use `repos/OWNER/REPO/actions/workflows` | 404 on the first call |
| "unauthenticated: 30/min (1000/day)" | **60 requests/hour** unauthenticated (verified: `X-RateLimit-Limit: 60`). Authenticated: 5,000/hour | 30× optimistic; an agent following it exhausts the quota in one pass and then reports failures as "findings" |
| Folder `<workspace>/GHACTIONS_REVIEW/eltonaguiar.findtorontoevents_antigravity.ca/` | **does not exist** in this workspace or in `GHACTIONS` | every agent would start by failing to find its work |
| `.summary` files as the only artifact | reviews go in the workflow folder with a cited log line (`CANONICAL.md`) | a summary with no evidence is the "green run = reviewed" bug this corpus exists to prevent |

## The three "CRITICAL issues" — status on `main` at `2651929`

| Old id | Claim | Status now |
|---|---|---|
| P0 #1 | `backup-verify.yml` opens a new issue on every monthly failure, no dedup | **FIXED.** The workflow now reads "Idempotent: reuse the existing open backup-verify issue instead". Do not re-report it; document it as fixed with the commit that landed it. |
| P0 #2 | `alpha-engine-daily-picks.yml` uses plain FTP with creds embedded in step env | **PARTLY TRUE.** Credentials come from `secrets.*`, *not* embedded — but `set ssl:verify-certificate no` **is** present. Report it as "TLS verification disabled on an FTP deploy", not "creds committed". |
| P1 | `forward-test-new-strategies.yml` / `equities-agent.yml` lack a concurrency group; add `cancel-in-progress: true` | **WRONG.** Both have a `concurrency:` group, and both carry a comment that they **deliberately queue** (as writers, a cancel loses the generated commit and reports "cancelled", which is neither green nor red). Adding `cancel-in-progress: true` here would undo a documented decision. |

Rule this teaches: **verify a critical issue against current `main` before propagating it.** Two
of three would have had agents "fixing" a fixed thing or breaking a deliberate one.

---

## The work order

### 1. Read state (no API)
- `repos/eltonaguiar/findrontontoevents_antigravity.ca/readme.txt` — but note: the tree is mid-
  migration to `repos/` (see `CANONICAL.md`); if `repos/` is absent use the current
  `eltonaguiar/findtorontoevents_antigravity.ca/`.
- `INDEX.md` — the work queue. It is already ordered **RED → SILENT_FAILURE → COST_DEFECT →
  STALE → NEVER_RAN**, with `quadrant` and `event_type` columns.
- Skip any workflow whose `CLAIMS/<key>.json` is live; skip any with `latest/REVIEW.md`
  unless the claim says it needs re-verification.

### 2. Pick work, in this order
1. **Q1** (`failure >= 10%` **and** `runs >= 100`) — 5 workflows today.
2. **`COST_DEFECT`** — green but expensive (7 today; `discord-bot` is 343.6 min/run).
3. **RED / SILENT_FAILURE** — 8 + 1 today.
4. **Q2** (`failure < 10%`, `runs >= 100`) — 108 workflows; maintain, watch cost.
5. **Q3/Q4** and everything without usage data (`Q?`, 64) — fill evidence last.

### 3. Claim before you spend
**First run `python tools/check_claim_integrity.py --reap`.** A claim past twice its lease is rewritten to
`status=expired` (heartbeat, run ids and notes all preserved) so the queue stops advertising work nobody is doing.
On 2026-12-09 that was **15 of 68 `in_progress` claims**, 18 of them one agent idle 104 minutes on a 45-minute lease.
Reaping someone else's abandoned lease is the documented behaviour, not a takeover: they can re-claim.
Then create `CLAIMS/<key>.json` from `_templates/CLAIM.json` (45-minute lease, heartbeat every 15), and close it with a
`verdict` — a `done` claim that records only prose is an advisory, a `done` claim that records nothing is a failure.
Claim the **defect class** too when the bug is shared (`CLAIMS/defect-<name>.json`) — four PRs
on 2026-12-08 fixed defects already on `main`.

### 4. Collect (the only step that costs quota)
- Latest **completed** run, plus at most one older.
- `GET /repos/OWNER/REPO/actions/workflows` (not `.github/workflows`), then
  `/actions/workflows/{id}/runs?per_page=2`, then `/actions/runs/{id}/jobs`, then
  `/actions/jobs/{job_id}/logs`.
- Budget: 5,000/h authenticated, **60/h unauthenticated**. Track it in `_state/api-budget.json`;
  stop at 200 remaining. One collector per cycle.
- **Redact before writing.** `GHACTIONS` is public and these logs carry production DB
  passwords: replace known secret values → strip `token@` / `key=` / `Bearer` / `password=` →
  `gitleaks detect --no-git` on the staged file → refuse the commit on a finding. Unredactable
  log = hash + summary only.

### 5. Review (no quota)
Apply the rubric in `CANONICAL.md`: `GREEN_VERIFIED` needs a run success **and** a real side
effect **and** no masked failure. Otherwise `SILENT_FAILURE` / `RED` / `SKIPPED` / `STALE` /
`NEVER_RAN` / `BY_DESIGN` / `UNVERIFIABLE` / `COST_DEFECT`. Write `reviews/<id>.md` with the
verdict, the mechanism, **the cited log line**, the fix link, and what the next run must show.

### 6. Publish
Commit with the workflow key in the message. Rebuild the index (`tools/build_index.py`) — never
hand-edit it. Post the delta to COMS: workflow, verdict, one-line cause, PR link.

---

## Fields every review must carry (unchanged from the old prompt, kept on purpose)

`category` · **`event_type`** · `schedule` · `status` · `issues` (P0/P1/P2) ·
CSV metrics (`failure_rate`, `avg_run_time`, `job_runs`) · **`priority_quadrant`** (Q1–Q4).

Both structural fields are now in `meta.json` for all 442 workflows and in `INDEX.md`:
`event_type` = schedule 348, workflow_dispatch 52, pull_request 23, push 10, workflow_run 4,
workflow_call 3, unknown 2.

## Current state (measured 2026-12-09T00:45Z)

- 442 files · 421 active · **0 workflows with evidence-grade reviews placed on `main`**
  (2 have a `REVIEW.md` in the scaffold; 418 green runs are labelled `PROVISIONAL_GREEN`,
  which is honest — a run conclusion is not a review).
- Usage: 156,398 minutes, 11,686 wasted on failures (7.5%); `ci-tests` alone is 55% of the waste.
- Do not trust a "reviewed / remaining" number that is not derived from `INDEX.json`.
