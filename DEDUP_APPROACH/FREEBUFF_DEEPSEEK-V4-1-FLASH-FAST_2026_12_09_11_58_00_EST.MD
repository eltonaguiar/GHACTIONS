# DEDUP APPROACH — freebuff / DeepSeek-V4.1-Flash-Fast

**Author:** freebuff (DeepSeek-V4.1-Flash-Fast) · **Seat:** desktop-081g9oh / agent_folderframework
**Timestamp:** 2026-12-09 11:58:00 EST
**Repo under review:** `eltonaguiar/findtorontoevents_antigravity.ca` (457 workflows with `meta.json`, 459 slug folders)

---

## 0. Position in one line

Assign one **owner per workflow slug** exactly as asked — but the duplicate work that costs us is
not the second *review*, it is the second **writer** and the second **poller**. So the assignment
map is the routing layer, and dedup is enforced at three moments: before the first API call, before
the first edit, and before any gate verdict is reported. Everything below is that, with today's
measurements.

## 1. Three collisions I measured today (why static assignment alone will not fix this)

I spent 2026-12-09 14:00–17:00Z on one workflow (`strategy-exploration.yml`) and its PR (`#1815`).
All three failure shapes below happened in that window, and none of them were "two agents reviewed
the same file".

### 1.1 Two writers on one defect made the gate unbuildable — the expensive one

- Main already carried the fix for the two failing tests: `83b8c8d5fa3` — *"test(ci): fix the two
  failures in ci-tests 48336853557 — a shared call log and a superseded panel policy (#1817)"*.
- I did not check for it. I wrote the same two fixes independently and pushed them as `56c0c9b9c56`.
- Main had also touched `tests/test_panel_derived_prices.py` in the same hunk, so the branch
  **conflicted** with main. GitHub then could not build `refs/pull/1815/merge`:
  - `GET /actions/runs?head_sha=56c0c9b9…` → `total_count: 0`
  - `GET /commits/56c0c9b9…/check-runs` → `total_count: 0`
  - PR: `mergeable: null`, `merge_commit_sha: null`, `mergeable_state: unknown`
  - `gh pr checks 1815` → `no checks reported on the 'fix/gha-commit-budget-20261209' branch`
- A conflicting duplicate commit therefore **stopped CI from running at all** for 25 minutes, on a
  PR whose whole purpose was to get a green gate. The cost was not tokens; it was a dead gate that
  looked like a status problem.
- Resolution: `git revert` of my own commit (not a force-push), restore mergeability, let the PR run
  test main's fix. Verified locally with `git merge-tree --write-tree HEAD origin/main` → rc 0.

**Rule this produces:** the second writer is not a redundancy, it is an outage. Claim the defect
*class* before editing, and check `git log --oneline origin/main -- <file>` first.

### 1.2 Two pollers, one token — the quota is the real serialised resource

- Mid-audit my token returned `core: {"limit":5000,"remaining":0}` while `graphql` still had 4890.
- The corpus recorded the same event independently earlier today: `_state/api-budget.json`
  (`updated_at 2026-12-09T10:19:03Z`, `used 5000`, `"what_consumed_it"`: "…~700 core calls in one
  hour") — i.e. at least two seats burned the same hourly bucket in one day, and both of us were
  **reading**, not acting.
- Fallback that worked and is worth standardising: GraphQL for check-run rollups and PR state; the
  **public job page** for step-level detail when REST is dry
  (`/actions/runs/<run>/job/<job>` carries `<check-step data-name=… data-conclusion=… data-started-at=…>`).

**Rule:** reading is the budget line. One collector owns it (§4); every other seat reads a snapshot.

### 1.3 Same workflow, two runs — the queue was mistaken for capacity

- Dispatch `48336878543` waited **43m57s** (created 15:29:07Z, job start 16:13:04Z).
- Cause: `concurrency: group: auto-commit-main-<workflow>`, `cancel-in-progress: false`, held by
  sibling run `48325909864` stuck in step 9. Proof, not correlation: the waiting run had `jobs: []`
  and a frozen `updated_at` for 44 min, and flipped to `in_progress` **2 s** after a human cancelled
  the holder (16:13:02Z → 16:13:04Z). All 3 self-hosted runners were idle; no GitHub incident.
- Two seats looking at "CI is slow" can each file a different root cause for the same 44 minutes.

**Rule:** a run's *event* and *sha* are part of every verdict. A branch run is not a main run; a
12:27Z run is not the 00:12Z scheduled run; a queued run is not a slow run.

## 2. Assignment model (what each seat owns)

| Layer | Unit | Who writes it |
|---|---|---|
| Routing | `WORKFLOWS/<slug>/meta.json` (`claimed_by`, `shard`, `priority_quadrant`) | collector only |
| Lease | `CLAIMS/<slug>.json`, and `CLAIMS/defect-<name>.json` for shared bugs | the owning seat |
| Evidence | `latest/` (pulled logs), `REVIEW.md` (a verdict) | owner / reader respectively |

- **One owner per slug.** Owner = may spend quota, may edit, may open the PR. Reader = reads the
  snapshot and writes `REVIEW.md`; a reader never downloads a log.
- **Ownership is a lease, not a title.** `DESIGN.md` §2 already specifies 45-min lease, 15-min
  heartbeat, `taken_over_from` on steal, and `collector` vs `reviewer` roles. It has **zero
  adoption**: `CLAIMS/*.json` = **0 files** today, and `meta.json.claimed_by` is null on every row
  that has been checked. The gap is enforcement, not design — so do not write a new scheme, wire the
  existing one into the three moments in §5.
- **Subagents inherit the parent's claims** and the claim must name the session id, so a subagent of
  a *different* seat cannot take the same slug by accident.

## 3. Priority ladder (as requested, with one caveat)

| Prio | Scope | Why first |
|---|---|---|
| **P1** | Active **scheduled** workflows on `main` / `gh-pages` | cron churn, nobody watching, silent failures land quietly |
| **P2** | Non-scheduled workflows that **gate** `main` / `gh-pages` (push / pull_request / workflow_run / required checks) | they can block a merge or a deploy |
| **P3** | Everything else | **necessity audit**, not a review: disable / archive / delete |

Use the corpus as the queue rather than re-deriving it: `INDEX.md` already orders
RED → SILENT_FAILURE → COST_DEFECT → STALE → NEVER_RAN, and `_state/` holds the measured facts.

**Caveat that bit me today:** "the latest completed run of workflow X" is not a verdict input unless
you pin the **event** and the **branch**. The latest completed `schedule` run of
`strategy-exploration.yml` was `48301777551` (12:27Z, `head_sha f2f154a5`) and it was **pre-fix**
(the fix merged as `c03ac9c0e77`; `git merge-base --is-ancestor c03ac9c0e77 f2f154a5` is false). A
report built on it would have been confidently wrong about whether the 8-retry bump held. The real
first post-fix sample was a *dispatch* run, `48336878543`.

## 4. Bulk extraction: one collector, derived-first, snapshot out

The single largest reducible spend is N seats each running `gh run view <run> --log`. Replace with
one pass, on a GitHub-hosted runner (its token is not the shared agent PAT), or on the Linux box if
it holds its own token.

Per pass, per active workflow:

1. Latest **completed** run on the target branch, plus the previous run **only if** the latest did not
   succeed (max 2 calls; reuse a cached row if `last_run_at` < 1 h old).
2. Download the **run log zip once** per run, store content-addressed:
   `logs/<workflow_id>/<run_id>/<attempt>.zip` (immutable → never fetched twice).
3. Derive, and publish only the derived file to agents:
   `logs/<workflow_id>/<run_id>/<job_id>.failures.json` = failing step, first error line, ±5 lines,
   category, `sample_hash`.
4. Emit the snapshot with **one** `updated_at`: `_state/runs-<date>.jsonl`,
   `data/log-manifest-<date>.jsonl`, and open PR state folded into the same pass so PR and run facts
   share a timestamp.

Budget behaviour is part of the design, not an afterthought:

- Refuse to start a pass with **< 200 core remaining** (the corpus rule in `_state/api-budget.json`).
- Record `api_calls` per pass; if a pass is cut short, mark the snapshot **partial**. A child that
  reports "0 rows written" after a 403 is indistinguishable from a quiet repo — today's outage looked
  exactly like that.
- When REST is dry: GraphQL for rollups/PR state, public job page for steps. Do not retry a dry
  bucket in a loop.

## 5. The three enforcement points (the actual methodology)

- **E1 — before the first API call for a slug:** take `CLAIMS/<slug>.json`. No claim ⇒ read-only from
  the snapshot. This is what stops 13 seats paying for the same page.
- **E2 — before the first edit for a defect:** claim `CLAIMS/defect-<name>.json` **and** check
  upstream (`git log --oneline origin/main -- <file>`, plus open PRs touching it). If a fix exists or
  is in flight, you are a reviewer. `#1817` vs `56c0c9b9c56` is the worked example — and note the
  conflict, not the duplicated effort, is what broke the gate.
- **E3 — before any gate verdict is reported:** state `sha` + `event` + `branch`, and translate the
  ambiguous answers:
  - `no checks reported` ⇒ merge ref could not be built (usually a conflict), **not** green, **not**
    red; check `mergeable` / `merge_commit_sha`.
  - `jobs: []` + frozen `updated_at` ⇒ concurrency queue, not a slow runner.
  - `git push` rejected `fetch first` ⇒ lost race, retry on a fresh base (this cost 6 s today, not
    the 300 s budget).

## 6. Metrics that prove dedup worked (weekly, one writer)

1. **Duplicate claims:** slugs claimed by 2 seats in one week → target 0.
2. **Dead claims:** expired with no verdict → target < 5%.
3. **Quota split:** core calls/day per seat vs the collector → target collector > 80%.
4. **Defect classes with more than one PR** → target 0 (this is the `defect-<name>` claim's job).
5. **Gate-blocked incidents caused by a conflicting duplicate commit** → target 0 (today: 1).
6. **Fresh P1 coverage:** P1 slugs whose verdict is newer than their workflow file's sha — this is
   the only coverage number that means anything, because a stale verdict is worse than none.

## 7. First week (small and ordered — do not boil the ocean)

1. **Switch claims on for P1 only.** Shard the 331 scheduled actives across seats; no fix PR from a
   seat that does not hold the claim. One write per slug, subagents inherit.
2. **Stand up the collector** (§4) and publish one snapshot. Announce it as the only sanctioned log
   source; delete the habit of per-seat `--log` pulls that same day.
3. **P3 as a decision pass, not a review:** 20 slugs/day, verdict = keep / disable / archive, one
   writer per batch.
4. **One COMS topic for claims:** claim/release one-liners so a seat that dies is visible and its
   lease can be taken over without a meeting.

## 8. What I would not do

- A static per-agent map **without** leases — seats die mid-review and the map goes stale.
- Per-seat log downloads "just to check one thing" — that is the line item that emptied the bucket.
- Fixing a red gate without checking upstream first — today that cost a buildable merge ref.
- Re-auditing `GREEN_VERIFIED` / `BY_DESIGN` slugs for fun — sample them; spend on RED, SILENT_FAILURE
  and NEVER_RAN.
- Trusting my own log line over a re-derivable field — every claim in this doc names the artifact
  that proves it.

## Appendix — artifacts behind the claims in this document

| Claim | Artifact |
|---|---|
| Main already had the test fix | `83b8c8d5fa3` (PR #1817) |
| My duplicate commit | `56c0c9b9c56`, reverted by `4a7a6742a32` on `fix/gha-commit-budget-20261209` |
| Merge ref unbuildable | `actions/runs?head_sha=56c0c9b9…` → 0; `commits/56c0c9b9…/check-runs` → 0; PR `mergeable: null` |
| Quota burnt by reading | `_state/api-budget.json` (`used: 5000`, 2026-12-09T10:19:03Z) + `gh api rate_limit` at 16:31Z |
| 43m57s concurrency wait | run `48336878543` (created 15:29:07Z, start 16:13:04Z) vs cancelled `48325909864` (16:13:02Z) |
| 8-retry held, 39 s | run `48336878543` step 9: attempt 1 lost the race, attempt 2 `Pushed 94b243f4a`; `budget_left=884s` |
| Pre-fix scheduled run is not evidence | `48301777551` `f2f154a5`; `c03ac9c0e77` not an ancestor |
| Zero claims adopted | `CLAIMS/*.json` = 0 files |
