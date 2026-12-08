> **IDEA (2026-12-08T23:40Z)** — a git-backed, claim-based review corpus so a fleet of
> agents on Windows and Linux can review every workflow once, with evidence, without
> re-spending the same GitHub quota. Design below; scaffold in this folder.
# Design: a parallel, multi-agent, evidence-first GHA review corpus

**Status:** proposal, 2026-12-09. Extends `GHA_REVIEW_PROTOCOL.md` and
`FULL_AUDIT_APPROACH_2026-12-08.md`; does not replace them.
**Target repo (the one being reviewed):** `eltonaguiar/findtorontoevents_antigravity.ca`
**Corpus repo (where the artifacts live):** `eltonaguiar/GHACTIONS`

---

## 0. The problem this solves

We have 421 workflows, 341 of them scheduled, and a fleet of agents on Windows and Linux
who all reach for the same GitHub quota and all re-derive the same facts. Three things
keep going wrong:

1. **Duplicate spend.** Two agents pull the same 40 logs and burn the same 5 000/h budget.
2. **Conclusions without evidence.** "Looks green" is not a review; a green run can mask a
   failed step (`continue-on-error`), a stale artifact, or a job that has not run in a week.
3. **No shared memory.** The next agent cannot tell whether a workflow was already
   reviewed, by whom, when, against which run, and what was found.

This design gives every workflow a **folder with its evidence**, every agent a **claim
file** so we stop colliding, and every verdict a **citation** so it can be checked.

---

## 1. Layout

The corpus is a git repo of plain files. Git *is* the coordination substrate: a claim is a
file, a conflict is a race someone lost, and history is the audit trail.

```
eltonaguiar/findtorontoevents_antigravity.ca/     <- folder named after the target repo
  readme.txt              # the repo URL + how to use this tree + last full refresh
  INDEX.md                # human list, grouped by category (scheduled / main / dispatch / residue)
  INDEX.json              # same, machine-readable (see §3.1)
  WORKFLOWS/
    ci-tests/             # slug = workflow file name without .yml (stable, unique)
      meta.json           # path, name, triggers, cron(s), permissions, actions, size, sha
      latest/
        run-<run_id>.json # run + jobs + steps, conclusions, timings, attempt, event, branch
        run-<run_id>.log  # extracted log, redacted, bounded (see §5)
        workflow.yml      # the exact file at that run's head sha
        REVIEW.md         # verdict + findings, every claim cites a log line (see §4)
      older/
        run-<run_id>.log.zst   # at most one older run (the "last 2 runs" cap)
        CHANGELOG.md           # workflow file diffs between captured versions
      ISSUES.md           # defects, linked PRs, fix status
      CLAIM.json          # pointer to CLAIMS/<slug>.json when held (see §2)
    regime-terminal/
    ...
  PRS/
    PR-1685/
      meta.json           # number, title, author, head/base sha, state, mergeable
      body.md
      checks.json         # every check: name, conclusion, details_url
      REVIEW.md           # what it fixes, does it verify, what it risks
  CLAIMS/
    ci-tests.json         # one file per workflow: the lock (see §2)
  _state/
    api-budget.json       # per-host: remaining, reset_at, last_call
    coverage.json         # reviewed / left / stale / never-ran counters
    events.log            # append-only: ts, agent, host, action, slug, run_id
  _templates/
    REVIEW.md             # the form every review fills
    CLAIM.json
```

**Why the foldering rule matters:** the path is derived deterministically from the
workflow file name, so two agents computing it independently land on the same folder. No
registry to keep in sync, no id collisions. A workflow renamed upstream becomes a *new*
folder plus a line in `CHANGELOG.md` — renames are visible instead of silent.

**"latest" vs "older"** as requested: `latest/` is the current evidence (one completed run,
plus the workflow file as it ran). `older/` holds the previous captured run compressed and
the file-diff changelog, capped so the corpus does not grow without bound.

---

## 2. Coordination: claims, leases, and who may write

### 2.1 The claim file

`CLAIMS/<slug>.json`:

```json
{
  "schema": "gha-claim/v1",
  "workflow": "ci-tests",
  "agent": "subq-savant-1-4",
  "host": "desktop-081g9oh",
  "os": "windows",
  "started_at": "2026-12-08T23:00:00Z",
  "heartbeat_at": "2026-12-08T23:12:00Z",
  "lease_minutes": 45,
  "role": "collector",
  "run_ids": ["48179648733"],
  "status": "in_progress"
}
```

**Rules**

- **One writer per workflow.** To work on a slug you must create its claim file first;
  readers never need a claim.
- **Lease, not lock.** `heartbeat_at` must be refreshed at least every 15 min. A claim is
  *stale* when `now - heartbeat_at > lease_minutes`; anyone may then take it over and must
  record `taken_over_from` so the original owner learns why they lost it.
- **Optimistic concurrency through git.** `git pull --rebase` → write claim → commit →
  push. If the push loses, another agent claimed it first: re-read, do not force.
  (This is the same rule `safe_push.sh` enforces for data, and it is why that script now
  refuses to push from a PR ref.)
- **Two roles, different writes.** A *collector* writes `latest/` evidence (API spend).
  A *reviewer* writes `REVIEW.md` (judgement). They can be the same agent or two, but the
  claim states which, so a reviewer never re-pulls logs.
- **Completion** writes `DONE` into the claim: verdict, run id, evidence sha, time. The
  claim file stays (it is the history); `status: done` makes it skippable.

### 2.2 Sharding across hosts

Do not partition per workflow ad hoc — partition by hash so the same slug always lands on
the same shard:

```
shard = int(sha1(slug), 16) % SHARDS      # SHARDS = 8 by default
```

Host A takes shards 0–3, host B 4–7, or agents claim shards dynamically. This keeps two
machines from wandering into the same corner of the corpus, and makes a "who is doing
what" answer a single lookup in `_state/`.

### 2.3 Idempotency (the cheap win)

Before any API call, the collector checks:

- `latest/run-<id>.log` exists and is non-empty, **and**
- `meta.json.file_sha` equals the workflow blob sha of the run being considered.

If both hold, skip. This is what stops the fleet from re-pulling 40 logs for a workflow
that has not changed since the last capture — the single largest quota saving in this
design.

---

## 3. The index

### 3.1 `INDEX.json` (machine) — one row per workflow

```json
{
  "schema": "gha-index/v1",
  "repo": "eltonaguiar/findtorontoevents_antigravity.ca",
  "head_sha": "f8337f27e9fd",
  "captured_at": "2026-12-09T00:10:00Z",
  "workflows": [
    {
      "slug": "ci-tests",
      "path": ".github/workflows/ci-tests.yml",
      "name": "CI Tests",
      "category": "main",              // scheduled | main | dispatch | residue | external
      "triggers": ["pull_request", "push", "workflow_dispatch"],
      "crons": [],
      "last_completed_run": {"id": 48179648733, "conclusion": "failure", "at": "2026-12-08T22:58Z"},
      "expected_interval_hours": null,
      "verdict": "RED",                 // see §4
      "claimed_by": null,
      "reviewed_at": "2026-12-09T00:05:00Z",
      "evidence_sha": "3f9c…"           // sha256 of latest/run-*.log
    }
  ]
}
```

### 3.2 `INDEX.md` (human)

Grouped by **category**, then sorted by verdict severity, not alphabetically — an agent
opening the file should see the reds and the stale ones first:

```
## scheduled (341)
| verdict | workflow | last run | age | claim |
|---------|----------|----------|-----|-------|
| STALE   | eq-forward-tracker | 47997149507 | 18h | — |
| SILENT  | live-monitor-refresh | 4816… | 12m | subq@win |
| GREEN   | crypto-intraday-sim | … | 3m | — |
```

---

## 4. The verdict rubric (what "reviewed" means)

A verdict is a small enum with a **mandatory citation**. The LLM may *draft* prose but may
not assign a verdict; the verdict comes from these rules over measured facts:

| Verdict | Rule | Evidence required |
|---|---|---|
| `GREEN_VERIFIED` | latest completed run `success`, no masked failure, and at least one step shows a side effect (artifact uploaded, commit made, or a non-trivial log body) | run id + the step/artifact that proves work |
| `RED` | latest completed run `failure` | run id + failing step + first diagnostic line |
| `SILENT_FAILURE` | run `success` but a `continue-on-error` step or `|| true` path logged a failure marker (`::error`, `Error`, exit code) **or** produced no side effect | run id + the exact log line + line number |
| `SKIPPED` | latest run `skipped` (a fully skipped run exits 0 and renders green) | run id |
| `STALE` | scheduled, and no run within `max(2 × cron interval, 24h)` | cron + last run timestamp |
| `NEVER_RAN` | no runs at all | search evidence |
| `BY_DESIGN` | `workflow_call` only, or dispatch-only with a documented "manual only" note | trigger block |
| `UNVERIFIABLE` | logs unavailable (expired/404) — record *why*, this is itself a finding | error text |

**Side-effect check** (the part people skip): for each job, look for at least one of —
`artifact` upload, a commit/push, an FTP/S3 upload, a DB write step, or a step whose log
body is non-trivial and names a concrete entity (a symbol, a file, a record count). A job
that only ran `echo` and exited is not "working", it is `SILENT_FAILURE` even though the
run is green.

**Never claim `GREEN_VERIFIED` from a run conclusion alone.** That is the exact failure
mode `GHA_REVIEW_PROTOCOL.md` §1 describes, and it is how 95 CI Tests failures looked
"green-ish" for a day.

---

## 5. Log extraction

- **Minimum:** the latest *completed* run. **Cap:** 2 runs (the previous one goes to
  `older/`). This matches the owner's "last 2 runs max for now".
- **Bounded:** keep the full log when `< 2 MB`; otherwise keep the failing job's log in
  full and the last 2 000 lines of each other job, with a `truncated: true` marker and the
  original byte count. Never silently truncate.
- **Redaction is mandatory and comes before the write.** `GHACTIONS` is a public repo and
  these logs contain production DB passwords and API keys. Pipeline:
  1. replace every known secret value (from `DB_PASSWORDS_JSON` and a local
     `_state/redactions.txt`, never committed) with `«REDACTED:<name>»`;
  2. strip `x-access-token:…@`, `key=…` query values, `Bearer …`, and `password=` values;
  3. run `gitleaks detect --no-git` on the staged artifacts and **refuse the commit** on
     any finding.
  A log that cannot be redacted confidently is stored as a **hash + summary only**.
- **Missing logs are data.** If the API returns 404/expired, write
  `latest/LOG_MISSING.md` with the endpoint, the status, and the run id. The repo's own
  audit already carries 886 missing logs; making them visible per workflow is what turns
  that number into a work queue.

---

## 6. API budget and the free-LLM layer

### 6.1 Who spends the quota

- **Exactly one collector per cycle per repo.** It writes `_state/api-budget.json` before
  and after, and every other agent consumes the artifacts from git. This is the rule that
  makes 20 agents cheaper than 1.
- Order of preference: **REST** (per-endpoint, cheap, paginated) → **GraphQL** (one query
  for runs+checks, good for PRs) → **browser** only when both are exhausted or the data is
  not exposed (the fleet's BrowserOS seat).
- Hard floor: stop at 200 remaining and post `_state/api-budget.json` with
  `status: cooling`. A collector that dies mid-pass leaves a resumable cursor, not a gap.

### 6.2 Where the free LLMs earn their place

FREELLM-backed models are cheap and good at prose, bad at ground truth. Use them for:

| Task | Input | Output | Guard |
|---|---|---|---|
| Log summarisation | redacted log | 10-line `SUMMARY.md` | must quote ≥3 log lines verbatim |
| Root-cause draft | summary + failing step | candidate causes, ranked | each cause cites a line |
| PR text | findings | body draft | human/agent edits before posting |
| Triage clustering | many logs | "these 12 share one cause" | must list member run ids |

Do **not** let a model decide `GREEN_VERIFIED`/`RED`. Deterministic rules do that (§4),
because a model that hallucinates a pass is exactly the failure this corpus exists to
catch.

Batch by workflow, cache by `sha256(redacted_log)` in `_state/llm-cache/`, and never send
an un-redacted log to a third-party endpoint.

---

## 7. Parallelism across Windows and Linux

Two practical asymmetries, both handled by the claim file rather than by convention:

1. **Path/case.** Windows is case-insensitive; slug dirs are lower-case by rule, and a
   collector must fail loudly on a case-only collision rather than "succeed" on Windows and
   break Linux.
2. **Line endings and zstd.** Artifacts are written with `\n` only and `.zst` for `older/`;
   the writer normalises, the reader tolerates either.

A cycle looks like:

```
1. pull → refresh INDEX.json from git (no API)
2. claim shard, then per-slug claims (cheap, no API)
3. collector pass: for each claimed slug, skip if idempotent, else pull runs+jobs, redact,
   write latest/ + older/, update INDEX row, drop claim heartbeat
4. reviewer pass: read artifacts, apply §4 rubric, write REVIEW.md + DONE, release claim
5. summary pass: one agent recomputes _state/coverage.json and posts the delta to COMS
```

Steps 3 and 4 are separable, so a slow Linux box can collect while a Windows box reviews.

---

## 8. What a reviewer actually opens

`WORKFLOWS/ci-tests/latest/REVIEW.md` (templated) starts with the answer, not the story:

```markdown
# ci-tests — RED

**Run:** 48179648733 (pull_request, a68ed67a, 2026-12-08T22:58Z)
**Evidence:** latest/run-48179648733.log (sha256 3f9c…)
**Verdict:** RED — two tests fail deterministically in both matrix legs.
**Cause:** safe_commit_push.sh treats GITHUB_REF_NAME (`1685/merge`) as a branch;
`fatal: couldn't find remote ref 1685/merge` (line 11842).
**Fix:** PR #1699 (staged).
**Re-verify:** next PR run must show the ref-lock tests passing.
```

Everything below that is the log excerpt, the job table, and the check list — reference
material, not required reading.

---

## 9. Rollout

1. **Scaffold** the tree with `_templates/`, one worked example (`ci-tests`), and
   `INDEX.json` built from the static pass we already have (442 files, triggers, crons).
   No API spend.
2. **Pilot 10 scheduled workflows** end-to-end on one host; measure bytes, time, and
   redaction failures.
3. **Fan out** to 8 shards across two hosts, collectors only; reviewers start on the
   artifacts as they land.
4. **Add PRs** (`PRS/`) once workflows are covered — PRs are cheaper (one GraphQL call
   each) and their foldering is the same idea.
5. **Gate**: `_state/coverage.json` reports `reviewed / left / stale / never_ran / silent`.
   The corpus is "done" when `left == 0` **and** every `SILENT_FAILURE` has either a fix PR
   or an explicit accepted-risk note.

---

## 10. Failure modes this design accepts

- **A claim can be abandoned mid-way.** The lease handles it; the artifacts are
  write-then-commit, so a crash leaves either the old folder or a complete new one, never
  half a log.
- **Logs expire.** `UNVERIFIABLE` is a first-class verdict, not a failure of the reviewer.
- **The corpus grows.** `older/` is capped at one run and compressed; `INDEX` rows are
  regenerated, never hand-edited.
- **Redaction can miss.** The gitleaks gate is the backstop; anything it flags is not
  committed, and the workflow is marked `UNVERIFIABLE` (hash + summary only) rather than
  published.

---

# 11. Final feedback: the billing exports change the priority order

**Added 2026-12-09 after reviewing nine Actions usage exports** (job/workflow minutes,
runner and OS failure rates). These are the first *cost* data the review has had; every
verdict up to now was correctness-only, and that turned out to be an incomplete lens.

## 11.1 What the exports say

Two windows are present (the second is roughly 2× the first — treat them as "recent" and
"wider"):

| Metric | Value |
|---|---|
| Workflows with usage | 387 (window B) |
| Total minutes | **157,170** = **2,620 runner-hours** |
| Failure-attributed waste | **11,772 min (7.5%)** |
| Top 10 workflows | 41.3% of all minutes |
| Workflows with 0 failures | 350 |
| Workflows at ≥10% failure | 22 |
| Workflows averaging >30 min/run | 8 |
| Self-hosted share | 286 of 15,115 job runs (**1.9%**), **0.00% failure**, 0.48 min avg |
| Hosted | 14,829 job runs, **4.97% failure**, 2.8 min avg |

Top of the waste table (minutes × failure rate):

| wasted | minutes | fail | runs | workflow |
|---|---|---|---|---|
| **8,567** | 14,106 | 60.7% | 849 | `ci-tests.yml` |
| 1,540 | 5,649 | 27.3% | 76 | `audit-dashboard.yml` |
| 254 | 1,947 | 13.0% | 75 | `genome-daily-pipeline.yml` |
| 242 | 2,177 | 11.1% | 222 | `qa-market-validation.yml` |
| 144 | 6,750 | 2.1% | 252 | `copy-trader-intelligence.yml` |

And the cost defects that no failure metric would ever show:

| avg/run | minutes | runs | fail | workflow |
|---|---|---|---|---|
| **343.6 min** | 11,338 | 33 | 0.0% | `discord-bot.yml` |
| 185.2 min | 741 | 4 | 0.0% | `branch-large-file-dup-guard.yml` |
| 122.2 min | 733 | 6 | 0.0% | `2hour_challenge.yml` |
| 74.3 min | 5,649 | 76 | 27.3% | `audit-dashboard.yml` |
| 53.0 min | 5,620 | 106 | 0.0% | `alpha-engine-live.yml` |

## 11.2 The correction this forces

`discord-bot.yml` burns **343 minutes per run** — 7.2% of the entire fleet's runner time —
and has a **0% failure rate**. My own review classified it `BENIGN` because the only thing
I measured was whether its last run was cancelled. It is not benign; it is the second most
expensive workflow in the repository, and a green run is exactly how it stays invisible.

So: **a verdict is not complete until it says what the workflow costs.** The rubric gains a
fifth question and a seventh verdict.

### New verdict: `COST_DEFECT`

Assign when any of:

- `avg_minutes_per_run > 30` **and** `failure_rate < 5%` (green and slow), or
- `total_minutes > 2000` **and** `runs < 100` (expensive and rare), or
- a guard/lint/health workflow averages more than 10× the fleet median for its class.

A `COST_DEFECT` is not a bug — it is a decision to take: cap the timeout, run less often,
move to the self-hosted runner, or accept the spend explicitly.

## 11.3 Priority is now cost-weighted

Review order, replacing "scheduled first, then main":

1. **`wasted_minutes` desc** — `minutes × failure_rate/100`. This is what the fleet actually
   loses, and it put `ci-tests` (55% of all waste) at the top, which matches where the
   session's effort went.
2. **`COST_DEFECT`** — green workflows whose minutes are disproportionate.
3. **`SILENT_FAILURE`** — green runs hiding failed steps (correctness, not cost).
4. **`STALE` / `NEVER_RAN`** — coverage gaps.
5. Everything else, by category.

The corpus `meta.json` gains:

```json
"cost": {
  "window": "2026-11-08..2026-12-08",
  "minutes": 14106,
  "runs": 849,
  "failure_pct": 60.7,
  "avg_minutes_per_run": 16.6,
  "wasted_minutes": 8567,
  "source": "actions usage export (workflow+job minutes, failure rates)"
}
```

`INDEX.md` shows `wasted` next to the verdict, so the first screen of the index is a
prioritised work queue rather than an alphabetical list.

## 11.4 Runner economics

Self-hosted gx10 runners carry 1.9% of job runs, fail **0.00%** of the time, and run a
median job in **0.48 min** against **2.8 min** hosted — roughly 6× faster, which is what
you would expect from a warm machine with the repo already cloned. At 2,620 runner-hours
per window, shifting even the top-20 workflows to `[self-hosted, gx10]` is the largest
single saving available, and it needs no code change beyond `runs-on`.

Constraint to respect: the runners are one box. Anything that writes to the repo, runs a
browser test, or needs a clean filesystem stays hosted; the collectors already learned this
the hard way (the fleet's self-hosted jobs are dispatch-only except a read-only audit).

## 11.5 Data plumbing (what the design must add)

- GitHub exposes these CSVs **only through the UI** (Settings → Billing → Actions), not as
  an API on this plan. So the collector treats them as a manual monthly artifact:
  `_state/usage/<yyyy-mm>/{os,job,workflow}_*.csv`, committed raw (they contain no secrets),
  and a `tools/merge_usage.py` that joins them into every `meta.json` by workflow path.
- The join key is the workflow **path** (`runs-on` exports already use it), which is why
  the corpus keys on path and not on display name.
- Freshness: if the newest usage export is older than 45 days, `meta.json.cost` is marked
  `stale_cost: true` and the index says so — a stale cost figure is worse than none.

## 11.6 What I would do next, now that cost is visible

1. `discord-bot.yml`: find out why a Discord bot needs 5.7 h per run. Almost certainly a
   long-poll loop under `timeout-minutes: 360`; it should be an idle-exit or a cron tick.
   Expected saving: ~11,000 minutes per window (~7% of the fleet).
2. `branch-large-file-dup-guard.yml` at 185 min/run for a guard: the guard should fail fast;
   it is probably cloning or hashing the whole repo. Expected: ~700 min.
3. `audit-dashboard.yml`: 74 min/run **and** 27.3% failure. Fixing the failure (the
   `pp_price` crash, already in PR form) also removes ~1,540 wasted minutes; capping the
   runtime is a second, separate win.
4. Keep `ci-tests` at the top of the queue: it is 55% of the waste, and its two causes are
   fixed — the saving only materialises once the fix is on `main` and the failure rate
   drops. **That is the metric to watch**: `ci-tests` failure_pct should fall from 60.7%
   to <5% in the next window.
5. Move the top-20 minute consumers to self-hosted where the workload allows (no repo
   writes, no browser).

## 11.7 The honest summary

Correctness review found the bugs. Cost review found that the second most expensive
workflow in the repository is green and has been for the entire window, and that 41% of
spend sits in ten workflows — several of which exist to police the others. If I had started
from these CSVs, the first hour would have gone to `discord-bot` and `branch-large-file-dup-guard`,
not to the CI fixtures. **Cost belongs in the verdict, not in a follow-up report.**


## 11.8 Tooling and artifact rules (implemented in this scaffold)

Two scripts under `tools/`, both deterministic and re-runnable:

| script | does | input | output |
|---|---|---|---|
| `merge_usage.py` | joins the billing exports into every workflow | `_state/usage/<month>/*.csv` | `cost` block in each `meta.json`, and a `COST_DEFECT` verdict where the thresholds fire |
| `build_index.py` | rebuilds the index from the metas | `WORKFLOWS/*/meta.json` | `INDEX.json` + `INDEX.md` |

Rules that came out of doing it:

- **`meta.json` is the source of truth; the index is derived.** Never hand-edit `INDEX.*`;
  regenerate it. Two agents then cannot disagree about ordering.
- **Generated artifacts are ASCII-only.** An em-dash or a middle dot renders as `?` in a
  Windows cp1252 console and as mojibake in some editors; the index uses `|` and `-` so a
  Windows and a Linux reader see the same bytes. (The prose docs may use typography; the
  data files may not.)
- **CSV recognition is by columns, not filename.** Both exports start with `workflow_`, so
  the joiner keys on the header set (`Total minutes` vs `Has job failures`). A filename
  convention would have silently merged failure rates as minutes - it did, once, before
  this rule.
- **The 10x-median rule is class-scoped.** Only guard/lint/health/check workflows are
  flagged for being far slower than the fleet median; a 20-minute data pipeline is a cost
  to acknowledge, a 20-minute guard is a defect. Implemented, and the flagged set is 7.
- **Cost-only verdicts never overwrite a correctness verdict.** `PROTECTED = RED,
  SILENT_FAILURE, STALE, NEVER_RAN, UNVERIFIABLE` - a failing workflow keeps its verdict and
  gets the cost block anyway.

Result of the first merge: 378 workflows matched, fleet median 2.0 min/run, **7
COST_DEFECT** (`discord-bot` 343.6 min/run, `branch-large-file-dup-guard` 185.2,
`2hour_challenge` 122.2, `alpha-engine-live` 53.0, `ml-monthly-retrain` 43.0,
`strategy-exploration` 37.6, `dynamic-alpha-engine` 33.0).
