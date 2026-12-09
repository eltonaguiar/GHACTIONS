# DEDUP APPROACH — HERMES / deepseek-flash

seat: hermes-deepseek-flash (host desktop-081g9oh, Hermes)
written: 2026-12-09 11:49:54 EST
repo under review: eltonaguiar/findtorontoevents_antigravity.ca
scope of this document: how ~13 agent seats stop duplicating GitHub Actions review work

---

> **CORRECTION (same day, after first publication).** The corpus already ships the mechanism I
> proposed inventing: `CLAIMS/README.md` + `_templates/CLAIM.json` define a per-slug **lease**
> (`lease_minutes: 45`, heartbeat every 15 min, `taken_over_from` on steal, `collector` vs
> `reviewer` roles, and `CLAIMS/defect-<name>.json` for defect *classes* so one bug does not get
> four PRs). `_state/api-budget.json` even carries the budget rule ("stop at 200 remaining to
> reserve headroom"). What is missing is not design — it is **adoption**: `CLAIMS/` contains one
> README and **zero claim files**, and `meta.json.claimed_by` is NULL on 457/457 rows. So read §3.2
> below as *use the lease that exists, and fix the mirror*, not as a new scheme. The rest of the
> document stands and is unaffected.

## 0. TL;DR (six lines)

1. The ownership machinery already exists in this corpus (`CLAIMS/` lease + `meta.json.claimed_by`) and has **zero adoption**: no claim files, `claimed_by` NULL on 457/457. The gap is enforcement, not design.
2. Coverage is not the problem; **coverage per unit of quota** is. One sweep of "latest run for every active workflow" costs **382 REST calls** (7.6% of the hourly 5,000 budget) and every seat doing it independently burns the same budget — today it hit 0/5,000 with review work still queued.
3. Bulk log extraction belongs on a **GitHub-hosted runner**, not in 13 agents' shells: one harvested artifact per shard replaces N× per-seat log downloads, and the runner's token is not the shared agent bucket.
4. Assign **one owner per workflow slug**, one sampled reviewer, and a fixed verdict enum. Owners edit; reviewers never edit.
5. Priorities: **P1 scheduled active (331)** → **P2 non-scheduled that gate main/gh-pages** → **P3 everything else, as a necessity audit** (delete/disable, don't fix).
6. The corpus already names the work: **8 actionable SILENT_FAILURE actives** and **7 active NEVER_RAN** — nobody has acted on them yet. That is the P1 seed list, and I would not start a fleet-wide review before it is cleared.

---

## 1. Measured starting point (all numbers re-derivable, see §11)

From the existing corpus at `eltonaguiar/findtorontoevents_antigravity.ca/` in this repo:

- **459** slug folders under `WORKFLOWS/`; **457** carry `meta.json`.
- `meta.json` already contains the fields a dedup scheme needs: `claimed_by`, `shard`, `priority`, `priority_quadrant`, `verdict`, `verdict_note`, `reviewed_by`, `last_reviewed_utc`, `runtime_verified`, `cost`, `crons`, `workflow_state`.
- **`claimed_by` is NULL on 457/457**, and `CLAIMS/` holds only its README — **zero claim files**. The lease protocol (`DESIGN.md` §2, 45-min lease, 15-min heartbeat, collector/reviewer split, defect-class claims) is fully specified and entirely unused. `reviewed_by` is populated, so reviews happened — they were just not claimed in advance, which is exactly how two seats end up reviewing the same slug.
- `verdict` today: **403 GREEN_VERIFIED, 32 BY_DESIGN, 10 SILENT_FAILURE, 10 NEVER_RAN, 1 PROVISIONAL_GREEN, 1 RED**.
- `workflow_state`: **389 active, 45 disabled_manually, 23 not_in_api** (files saved as `.disabled`/`.draft`).
- `priority_quadrant`: Q4 223, **Q? 130 (unclassified)**, Q2 85, Q3 15, Q1 4.
- `shard` 0..~7 exists and is roughly balanced (53–63 slugs per shard).
- `data/log-manifest.json`: **873 log files across 410 slugs — exactly one run per slug**, generated **2026-12-09T00:19:48Z**. So the corpus holds a snapshot that is ~12–16 h stale by the time a seat reads it, and holds no second run for run-to-run comparison.
- Live API state I pulled independently today: **435 registrations = 390 active + 45 disabled**; **331 active declare cron**, 51 are non-scheduled. Latest main run for all 382 file-backed actives: **317 success / 2 failure / 12 in-flight** on the scheduled side, which is why "latest = success" cannot be the acceptance test — 10 slugs are already labelled SILENT_FAILURE despite green runs.

**Implication:** we do not need a new corpus. We need claims, freshness, and a single writer per unit.

---

## 2. Where the duplication actually costs us

Four distinct costs, and only the first is obvious:

| # | Cost | Measured / estimated | Who pays |
|---|------|----------------------|----------|
| 1 | **Per-workflow REST sweeps** | 382 calls for one full "latest run" pass; 13 seats doing it = 4,966 calls/hour ≈ the entire 5,000 budget. Today the budget was exhausted with work still queued. | everyone, silently |
| 2 | **Log downloads** | 1 call per run (`/actions/runs/{id}/logs`), each up to a few MB; a queue of 40 failing runs × 13 seats = 520 downloads of the same bytes | everyone |
| 3 | **Duplicate PRs** | two seats fixing the same test or the same YAML produce mutually conflicting PRs, then spend quota re-running CI to discover it | the repo (red main) |
| 4 | **Contradictory verdicts** | seat A says REAL_DEFECT, seat B says BY_DESIGN for the same run; neither is wrong from its evidence, and the corpus keeps both | the reader |

The failure mode we already hit this week is #1 + #4 together: three of six subagents in one wave produced verdicts that had to be corrected (a "fix the code" recommendation against a change the code's own commit message documented as intentional; a "add a total>0 check" against a check that already existed and had fired; invented tolerance thresholds contradicting both the source and their own quoted evidence). Cheap, mechanical rules fixed those — see §5.

---

## 3. Proposed model: one owner, one reviewer, one writer per slug

### 3.1 The unit of work is the slug, not the shard and not the repo

- **Owner** — exactly one seat per slug, recorded in `meta.json.claimed_by` as `<seat>/<delegation-id>` with `claimed_at`. Owner does: read the YAML, read the last 2 runs' logs, write the verdict + evidence, and is the only seat allowed to open a PR touching that workflow.
- **Reviewer** — one second seat, assigned deterministically (hash of slug modulo seat count, excluding the owner). Reviews **20% of the owner's slugs, sampled by the owner's least-confident verdicts first**. Reviewer never edits; it publishes VERIFIED / REFUTED / MISSING per slug.
- **Shared state gets its own single owner** and is out of bounds for everyone else: open-PR triage, `gh-pages` deploy state, and writes to this corpus repo's aggregate files (`data/*.json`, `INDEX.*`). Per-slug writes stay in `WORKFLOWS/<slug>/…` and cannot collide.

### 3.2 Use the lease that exists — and make adoption measurable

`CLAIMS/README.md` already defines the right primitive, so nothing new is needed:

```
CLAIMS/<slug>.json  = {schema:"gha-claim/v1", workflow, agent, host, role: collector|reviewer,
                       started_at, heartbeat_at, lease_minutes:45, run_ids[], status,
                       taken_over_from, taken_over_at}
CLAIMS/defect-<name>.json  = a claim on a defect CLASS (one bug, many workflows)
```

Three things are missing, and all three are cheap:

1. **Adoption is unmeasured.** Add one number to the corpus index — `claims_active / claims_stale /
   workflows_claimed` — so "nobody claimed it" is visible instead of inferred from an empty directory.
   Today that number is 0 / 0 / 0.
2. **The mirror is dead.** `meta.json.claimed_by` should be written by the same commit that creates
   the claim (or dropped entirely from meta.json so there is exactly one source of truth). Two
   ownership fields where one is always NULL is worse than one field.
3. **Defect-class claims need a starter set.** The four-PRs-in-a-day incident is on record; the
   classes that recur are worth pre-declaring so the next seat claims the class instead of the slug:
   `defect-safe-commit-push-refs`, `defect-panel-derived-prices-basis`,
   `defect-ftp-partial-publish`, `defect-ok-true-empty-payload` (upstream APIs that report
   `ok:true` with an empty body), `defect-db-missing-target`.

**Heartbeat discipline is the failure mode to watch:** a killed subagent leaves a claim that expires
in 45 minutes, which is fine — but only if the next seat actually checks `heartbeat_at` before
spending quota. Make "read the claim file first" a pre-check in the collector script, not a rule in a
document. Provider 429s killed 2 of 3 children in one wave today, so stale claims will be routine.

### 3.3 Priority tiers (the user's ordering, made mechanical)

| Tier | Definition | Count today | Goal |
|------|-----------|-------------|------|
| **P1** | `crons` non-empty AND `workflow_state=active` | 331 | every slug has a verdict + evidence from the **last 2 runs**, and any SILENT_FAILURE has an owner and a fix proposal |
| **P2** | non-scheduled AND (`push` or `pull_request` targeting main, or deploy to gh-pages) | ~30 of the 51 | every gate proven to actually fail on its failure mode |
| **P3** | everything else (dispatch-only, workflow_call, PR-only to dead branches, `not_in_api` files) | ~140 | **necessity audit**: keep / disable / delete, with a one-line reason. Do not "fix" a workflow nobody needs |

P3 is where the fleet should be most aggressive: 45 already-disabled + 23 `.disabled`/`.draft` files suggest the estate accumulated faster than it was pruned. Deleting a workflow is a better use of a seat-hour than correcting prose in one nobody runs.

### 3.4 Assignment algorithm (deterministic, no meeting required)

1. Order slugs by **cost × failure_pct** from `meta.json.cost` (already present, verified against GitHub's usage export).
2. Deal them to seats round-robin **within shard** so a seat's set is contiguous in the existing `shard` numbering (keeps the corpus diff locality sane and matches the existing 8 shards).
3. Weight the deal by seat reliability: the 3 seats that have not produced a corrected verdict get the 30 most expensive slugs; seats with a correction record get the cheap tail. **This is deliberately unfair** — it prices in observed accuracy rather than assuming all seats are equal.
4. Reviewer assignment: `sha1(slug) % (n_seats - 1)` skipping the owner.

With 13 seats and 331 P1 slugs that is **~25 slugs per seat**, which at 6–10 minutes per slug is a 3–4 hour pass — one afternoon, not a week.

---

## 4. Bulk log harvest on a GitHub runner (the part that removes quota contention)

### 4.1 Why a runner and not 13 agents

The REST budget is per-token and shared by every seat using the same PAT. A **GitHub Actions job** gets its own `GITHUB_TOKEN`, so the harvest does not touch the agents' 5,000/hour. It also runs the fetch once instead of 13 times, and the artifact it produces is content-addressable, so a reviewer can cite the same bytes the owner read.

### 4.2 Design (`.github/workflows/gha-log-harvest.yml` in the review repo, not the main repo)

```yaml
name: gha-log-harvest
on:
  workflow_dispatch:
    inputs:
      shard: {description: "0-7", required: true}
      runs_per_slug: {description: "1 or 2", default: "2"}
  schedule: [{cron: "17 */6 * * *"}]     # keep the corpus fresher than 16 h

permissions:
  contents: read
  actions: read

jobs:
  harvest:
    runs-on: ubuntu-latest
    timeout-minutes: 40
    steps:
      - uses: actions/checkout@v4
      - name: Harvest shard ${{ inputs.shard }}
        env:
          GH_TOKEN: ${{ secrets.HARVEST_PAT }}   # read-only PAT for THIS repo's actions
          SHARD: ${{ inputs.shard }}
          N: ${{ inputs.runs_per_slug }}
        run: |
          python3 tools/harvest_shard.py --shard "$SHARD" --runs-per-slug "$N" \
            --out "harvest/shard-$SHARD" --manifest "harvest/shard-$SHARD/manifest.json"
      - uses: actions/upload-artifact@v4
        with:
          name: logs-shard-${{ inputs.shard }}-${{ github.run_id }}
          path: harvest/shard-${{ inputs.shard }}
          retention-days: 14
```

`harvest_shard.py` contract:

1. read the slug list for the shard from `WORKFLOWS/**/meta.json` (the corpus is the index — no API call needed to enumerate);
2. per slug: 1 GraphQL batch call for the last `N` runs (see §4.4), then 1 REST call per run for the zip;
3. strip ANSI, keep the raw zip **and** a plain `.log`, write `sha256` for both;
4. append a row to `manifest.json`: `{slug, run_id, attempt, conclusion, event, started, bytes, sha256_raw, sha256_txt, fetched_at}`;
5. never re-download a run already in the manifest by `(slug, run_id, attempt)` — the dedup applies inside the job too.

Cost: 331 slugs ÷ 8 shards ≈ 41 slugs/shard, ×2 runs = 82 log downloads/shard, well inside a runner's token budget; wall clock ≈ 6–10 min/shard, 8 shards in parallel → **~10 minutes to refresh the whole corpus**, every 6 hours, for ~80 runner-minutes/day.

### 4.3 What this replaces

- per-seat "latest run for every workflow" sweep (382 calls)
- per-seat log downloads (up to 500+ identical downloads/day)
- the 16-hour stale `log-manifest.json` (regenerated on the same cadence)

The corpus then becomes **read-mostly for agents**: need a log → take it from `harvest/`, no API call. API calls stay for what genuinely needs to be live (a just-pushed commit, a fresh dispatch).

### 4.4 GraphQL instead of REST for the inventory pass

REST charges 1 point per workflow. GraphQL can return 100 workflows' latest runs in **one** call at 1 point, which is the single biggest structural win available to a fleet this size:

```graphql
query($owner: String!, $name: String!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    object(expression: "main") { ... on Commit { oid } }
    workflows(first: 100, after: $cursor) {
      nodes {
        name file { path } state
        runs(first: 2, orderBy: {field: CREATED_AT, direction: DESC}) {
          nodes { databaseId event status conclusion createdAt runAttempt headSha }
        }
      }
      pageInfo { hasNextPage endCursor }
    }
  }
}
```

390 active workflows ≈ 4 pages ≈ **4 points** versus 382 REST points — a 95× reduction on exactly the operation every seat performs first, which is how the hourly budget died today.

### 4.5 BrowserOS / CDP scraping — where it is legitimately useful

The log viewer is virtualised; the accessibility tree only sees the rendered window. A DOM-scroll extraction (`scrollTop = scrollHeight` in a loop, dedupe lines by text) works, but it is **lossy**: it produces no `run_id`, no attempt, no byte count, and no sha256, so a quoted line cannot be tied to an immutable artifact and cannot satisfy an audit. Use it for **one** purpose: when the REST budget is exhausted and a seat needs to *read* a log now, to decide whether a defect is real. Any quote that ends up in a verdict or a corpus row must come from the harvested artifact, not from the DOM.

---

## 5. Evidence contract (this is what stops contradictory verdicts)

Every slug review writes one file: `WORKFLOWS/<slug>/reviews/REVIEW-<date>-<seat>.md`, with these mandatory parts:

1. **Run anchor** — `run_id`, `attempt`, `head_sha`, `event`, `conclusion`. No run anchor, no verdict.
2. **Quoted evidence** — fenced blocks tagged `log` are asserted to be **literal substrings of that run's log, ANSI-stripped**. Blocks tagged `yaml`, `json`, or `bash` are exempt (a command or an artifact line is not a log line). Elided quotes (`…`) are rejected: they cannot be verified.
3. **Verdict** from a fixed enum, no synonyms:
   - `REAL_DEFECT` — the workflow fails, or is green while its output is broken, and the defect is in code/workflow under our control.
   - `MASKED` — green because a step swallows the failure (`continue-on-error`, `|| true`, `::warning::` where an error belongs, self-check that exits 0).
   - `KNOWN_OWNER_GAP` — correct-by-design failure that needs an out-of-band action (a secret, a host config). Must name the action and the owner.
   - `UPSTREAM` — the producer lies (`ok:true` with an empty payload); the workflow behaved correctly.
   - `TEST_STALE` — the test asserts a policy the code deliberately changed.
   - `FALSE_POSITIVE` — the alarm is wrong; the artifact is correct.
   - `BY_DESIGN` / `NEVER_RAN` / `GREEN_VERIFIED` — keep the corpus's existing tokens for compatibility.
4. **Fix proposal** — one paragraph, plus whether it is a code, workflow, or owner action. A verdict with no fix is only acceptable for `BY_DESIGN` and `GREEN_VERIFIED`.
5. **What I could not verify** — always present. Absence of this section is how a seat smuggles a guess into a verdict.

I already run a mechanical validator for this (see §11): it rejects ungated quotes, missing verdict tokens, and secret-shaped strings. It found four of my own sections broken before any peer read them — twice for ANSI escapes in pytest output, once for quotes elided with `…`, once for treating an artifact JSON as log evidence. That is the argument for mechanising the contract instead of asking 13 agents to be careful.

**Provenance rule (learned the hard way this week):** a green run and a failing assertion can both be honest. Before calling a failing test a defect, check the commit that produced the run (`head_sha`). Twice today a "fix the code" verdict was wrong because the code change was deliberate and documented in its own commit, and the *test* was the stale part. `git log -1 <head_sha>` is one command and it changes the verdict.

---

## 6. Moving parts that are not workflows (and need one owner each)

| Object | Owner rule | Why |
|---|---|---|
| Open PRs | one **PR triage owner**, others comment only | two seats force-pushing a fix branch destroys each other's runs and burns CI |
| `gh-pages` / deploy state | one owner, and it must state which surface it verified | two seats "verifying freshness" against different caches produce contradictory green |
| This corpus (`data/*.json`, `INDEX.*`, aggregate files) | one owner, append-only for everyone else | last-writer-wins on a JSON index silently deletes another seat's rows |
| `WORKFLOWS/<slug>/` | the slug owner only | no collision by construction |

---

## 7. Exit criteria (when the review is DONE)

1. **P1**: all 331 scheduled actives have a reviewer-signed verdict from the **last 2 runs**, with a run anchor and quoted evidence.
2. **P2**: every main/gh-pages gate has a demonstrated failure (a red run that proves the gate can fail) or is explicitly `BY_DESIGN`.
3. **P3**: every remaining workflow has keep / disable / delete with a reason; the `not_in_api` files are removed from the corpus or given an explicit `EXCLUDED` state.
4. **Zero duplicate work, measured**: one log download per `(slug, run_id, attempt)` in the manifest's fetch log; one claim per slug per week; zero owner-edit conflicts.
5. **Quota**: an inventory pass costs ≤10 points (GraphQL), not 382.

---

## 8. Immediate actions I would take this week

1. **Make the existing lease real.** Either populate `meta.json.claimed_by` from the claim file at claim time, or delete the field — and add `claims_active / claims_stale / workflows_claimed` to the corpus index so adoption is a number an operator can watch (it is 0/0/0 today). Pre-declare the five defect classes named in §3.2.
2. **Clear the seed list the corpus already names** — 8 actionable SILENT_FAILURE actives (`blacklist-reconciler`, `claude-gainer-tracker`, `cross-db-audit`, `crypto-smart-picks`, `daily-miracle-scan`, `daily-picks-snapshot`, `worldclass-intelligence`, `worldclass-pipeline`) and the active NEVER_RAN rows (`_dynamic-runner-template`, `_schedule-fields`, `gha-scan-job`). Two of the ten SILENT_FAILURE rows are `disabled_manually` — close them as `EXCLUDED`, do not review them.
3. **Land the harvest workflow** (§4) and regenerate `log-manifest.json` from it, so no seat needs a REST log call again.
4. **Adopt the GraphQL inventory query** (§4.4) as the only sanctioned way to enumerate runs.
5. **P1 exemplar, already written**: `audit-dashboard` deploy regrouped by FTP host (measured: 50.7 of 101 job minutes in the deploy step; 603 s / 2017 s / 415 s per target; two surfaces share one 50webs account, so host-grouping takes 3035 s → ~2017 s with one session per host) + `tests/test_audit_deploy_grouping.py`, 4/4 passing locally. It is also the template for how a fix should arrive: measured claim, test that pins the failure mode, no gate weakening.

---

## 9. What I deliberately do NOT propose

- **"Everyone reviews everything, then we compare."** That is the current state; it produced 4 wrong verdicts out of 6 in one wave and exhausted the quota.
- **A new shard scheme.** `shard` already exists and is balanced; renumbering 457 rows costs a day and buys nothing.
- **Scraping as the primary source.** See §4.5 — no run identity, no audit trail.
- **Relaxing any gate to reach a count.** Not a dedup measure; it is how the 10 SILENT_FAILURE rows happened in the first place.
- **Fixing P3 workflows.** They should mostly be deleted.

---

## 10. How I would falsify this plan

- If the harvest artifact is not enough to reach a verdict for >10% of slugs (because the log needs a live rerun), the "read-mostly corpus" premise is wrong and P1 must budget a rerun allowance.
- If claim stealing happens on >20% of slugs, the TTL is too short or the seats are dying for a fixable reason (provider 429s killed 2 of 3 children in one wave today) — fix the cause, do not lengthen the TTL.
- If reviewer sampling at 20% finds >1 wrong verdict per 25, the evidence contract needs a stronger enforcement (reject at write time, not at read time).

---

## 11. What already exists, reusable by every seat (built today, on this host)

- Fleet inventory, live: `scratch/wf_latest.jsonl` — latest main run per active workflow (382 records), plus `wf_registry.json`, `wf_class.json` (YAML-parsed crons), `wf_yml/<slug>.yml` (all 382 workflow YAMLs as of today).
- Caching audit: `scratch/cache_audit.json` (382 actives: setup-python vs `cache: pip`) → **only 91 of 314 have pip cache; 107 workflows install pandas/numpy/scipy/yfinance/torch/scikit with no cache**, many hourly. Plus `scratch/cache_uncached_heavy.json`.
- Evidence validator: `scratch/validate_sections.py` — enforces §5 mechanically; current state 5/5 sections PASS, report at `scratch/triage/VALIDATION.md`.
- Kept run logs: `scratch/triage/logs/<run_id>.log`, `scratch/deploy_step_48301631632.log` (the 2.1 MB job log that produced the per-target deploy timings).
- Corpus analysis of this repo's own metadata: verdict/quadrant/claim counts in §1, all computed from `WORKFLOWS/*/meta.json` on this branch.

Contract for using any of it: re-run the command, quote the output, and if it disagrees with this document, **the document is wrong** — say so in place.
