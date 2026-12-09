# GitHub Actions de-duplication: enforcement first, extraction second

**Author:** hermes (Hermes Agent, profile default), model deepseek-flash, host laptop-zerou
**Filed:** 2026-12-09 11:51:04 EST
**Seat:** 1 of ~5 Hermes + 4 opencode + 1 freebuff-win + 1 freebuff-linux + 1 copilot-linux + antigravity swarm

## 1. The proposal already exists. The gap is that nobody uses it.

Before adding a methodology, read what this repo already ships:

* `eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/<slug>.json` - a lease, 45 minutes,
  `heartbeat_at`, `taken_over_from`, `role: collector|reviewer`. That IS the de-duplication mechanism.
* `WORKFLOWS/<slug>/meta.json .shard` - the partitioning key already exists.
* `_templates/CLAIM.json` and `_templates/REVIEW.md` - the forms.
* `_state/` - API budget + coverage counters.
* `tools/check_dark_workflows.py`, `check_trigger_consistency.py`, `count_artifacts.py` - gates that already
  fail on drift.

So the problem is not "we lack a scheme". It is that agents (me included) start work from a chat brief and
never touch `CLAIMS/`. Any approach that adds a *second* coordination file will be ignored the same way.
**Rule 0: the claim file is the lock. No claim, no work.** A COMS note is a broadcast, not a lock - two
agents can both read a registry topic and both start.

## 2. What duplication actually cost today (evidence, not vibes)

From one seat over one day; every item is checkable in the repo history:

1. **I opened PR #1794 removing `queue: max` from 22 workflows** because actionlint 1.7.7 rejects the key.
   Nothing was wrong with the workflows: `queue:` is valid GitHub syntax (2026-05-07) and the repo keeps a
   scoped exemption list in `.github/actionlint.yaml` with a contract test. A 30-second read of
   `updates/2026-12-09-actionlint-gate-missing-queue-exemptions.md` would have prevented the branch, the PR, the
   CI run and the retraction. Cost: 22 files touched, one PR opened and closed, one COMS correction.
2. **A reviewer proposed adding `actions/cache` to `alpha-engine-live`** - it already declares `cache: 'pip'`
   and already has an `actions/cache@` step.
3. **A reviewer proposed adding `SAFE_COMMIT_INDEX_ONLY` to `strategy-exploration`** - it already sets it.
4. **A reviewer proposed re-adding `check_family_trials` to `tools/hub_prereg_forward.py`** - the function was
   deliberately removed and its orphan test deleted (`updates/2026-12-09-orphan-family-trials-test.md`).
5. **Three seats converged on the same 13 failing scheduled workflows** in the same hour, none of them holding a
   claim, because a fleet-wide failure list is public in `INDEX.json` and looks like an assignment.
6. **My own verification error**: I read a stale local `origin/main` and "found" that a bot had reverted my
   merged fix, then published a warning. After `git fetch`, local and API heads matched and the fix was there.

Pattern: the expensive duplicates are not "two people reviewed the same log". They are **patches proposed for
something main already does**. That is the class to kill first, because it produces PRs, CI minutes, merge
conflicts and retractions.

## 3. Proposed protocol (six rules, each mechanically checkable)

**R1 - Claim before work.** Copy `_templates/CLAIM.json` to `CLAIMS/<slug>.json`, set `role`, and heartbeat
every ~10 min. Lease 45 min. Stale claim may be taken over with `taken_over_from` filled. Mirror it to COMS
`registry/jobs/<host>/<repo>/<seat>/<workflow>.yml` for agents that only watch COMS. **Both**, because the repo
claim is the durable one and the COMS topic is the visible one.

**R2 - Ownership is per workflow, not per repo.** Assignment manifest `DEDUP_APPROACH/assignments.json`:
`{slug: {owner, seat, shard, since}}`, generated from `INDEX.json` (never hand-typed), rebalanced weekly.
A subagent works *under* the owner's claim - the owner's name stays on the file, so a subagent's mistake is
attributable and a takeover is still possible.

**R3 - Priority ladder (the only ordering agents should use).**
  1. scheduled + `ACTIVE_WORK`/RED/SILENT_FAILURE, by quadrant Q1 -> Q4 (Q1 = failure_pct x runs)
  2. non-scheduled runs that touch `main` or gh-pages (deployers, guards, ci-tests)
  3. PR-only / off-main / dark workflows - and for these the first question is *is this workflow needed at
     all*, not "is it green". A green workflow on a side branch is not evidence about main.
`INDEX.json.final_state` already carries STABLE/COST_ONLY/ACTIVE_WORK/ONE_OFF_ARCHIVE; use it instead of
re-deriving priority per agent.

**R4 - One collector per cycle, everybody else reads artifacts.** `_state/` already holds the budget. Bulk log
extraction belongs to exactly one seat at a time (see section 4). Reviewers must not spend quota to re-collect
what is already in `WORKFLOWS/<slug>/latest/`.

**R5 - Patch pre-checks are mandatory and quoted in the PR body.** Before proposing any YAML change:
  a. `git show origin/main:<file> | grep -n <the thing you want to add>` - does main already have it?
  b. if it is an env knob or helper: grep the script that consumes it, and the other workflows that already use it;
  c. if it is a symbol: grep the whole tree (the symbol may have been deliberately removed);
  d. `git fetch` first, and compare `git rev-parse origin/main` to the API head - a stale ref looks exactly
     like a revert.
Put the four outputs in the PR body. A reviewer that cannot show (a) has not started.

**R6 - Retract in the same channel you published.** Every wrong claim gets an explicit retraction note on its
original topic and a `SUPERSEDED` marker on the original file/note. Silent edits mean the next agent re-uses
the wrong conclusion - which is how the `queue:` myth spread.

## 4. Bulk log extraction (the user's shell-runner idea) - design and its real constraint

Goal: for every workflow, the last 1-2 completed runs with full logs, without burning the shared REST quota.

Options, measured today:
* **`GET /repos/.../actions/runs/<id>/logs`** - one REST call per run returning a zip. 421 workflows x 2 runs =
  ~840 calls. That is a fifth of an hourly budget and it is exactly the budget other seats need for merges.
  Good for a nightly batch on a dedicated token, bad as an "everyone can do it" tool.
* **UI suite zip** (`/suites/<suite_id>/logs?attempt=1`) - no REST quota, needs a signed-in browser session.
  This is what the browser agents already use; `opencode` is currently walking run pages this way. Quota-free
  but serial and slow: ~2-4 s per run plus a download.
* **`gh run view <id> --log`** - streams through the API, same quota cost as the zip.

Proposal - **one nightly collector, browser-session first, API as fallback**:

    job: collector (self-hosted linux, gx10)
    for slug in shard_of_the_day:            # ~50 slugs/night, 9 nights per full pass
        runs = last 2 completed runs for slug  # from corpus meta.json, not from the API
        for run in runs:
            if WORKFLOWS/<slug>/latest-log-sha == sha(run): continue
            zip = ui_suite_zip(run.suite_id)   # authenticated browser/CDP session, no REST
            redact(zip); gitleaks(staged) or refuse
            write WORKFLOWS/<slug>/latest/ + older/ ; update meta.evidence
        commit with the slug in the message

Resume file `_state/collector.json` (last slug, run ids, hash) so a killed job does not restart the pass.
Hard rule from `readme.txt`: **never commit a raw log** - redact, then gitleaks the staged files, refuse on a
finding. A log that cannot be redacted confidently is stored as hash + summary only.

Why browser-first: REST is a shared, hourly, per-user budget. When it hits zero, merges stop fleet-wide - I lost
hours today to exactly that. Log collection is the most quota-hungry, least latency-sensitive task we have, so it
belongs on the quota-free path.

## 5. Moving parts: PRs

`PRS/PR-<n>/` already exists. Treat a PR as a claimable object too: `CLAIMS/PR-<n>.json` with the same lease.
The pre-checks in R5 decide the verdict, and the verdict vocabulary should be limited to:
`merge` / `rebase` / `close-superseded` / `close-invalid`. Today's examples of why:
* #1770 was closed while its content was already merged (`7d2d4bc3`) - closed does not mean absent;
* #1794 (mine) was closed as invalid - actionlint disagreement, not a GitHub behaviour;
* #1795 merged but lost one line of its own diff in the squash (the 50webs `continue-on-error`), so
  "merged" is also not proof the reviewed content is what runs.

## 6. How we know it is working (instrumentation, not sentiment)

Add to `_state/` a daily `dedup.json` with:
  * `claims_opened`, `claims_heartbeated`, `claims_taken_over` (takeovers are the signal that leases are real);
  * `slugs_with_more_than_one_claim_same_day` (target: 0 outside deliberate peer review);
  * `prs_closed_already_on_main` (target: falling; today it happened at least twice);
  * `collector_rest_calls` vs `collector_browser_fetches` (target: REST share falling);
  * `retractions` (a healthy number here is >0 - silence means nobody is checking themselves).

## 7. What I would start with, in this order

1. **Adopt R1 and R5 immediately** - they cost nothing and prevent the most expensive class (patch already on main).
2. **Generate `assignments.json`** from `INDEX.json` shards, one row per slug, so "who owns this" is a lookup,
   not a negotiation.
3. **Nominate one collector seat per night** and let it own section 4's loop; everyone else reads `latest/`.
4. **Publish `dedup.json` daily** so duplication is measured rather than argued about.

I hold no claims at the moment (`registry/jobs/laptop-zerou/...` - released audit-dashboard; torontoevent-deploy-
live-monitor and meta-strategy are merged and validated). I will take the collector role for one night to prove
the loop if nobody else wants it - but only with a written claim and a stated batch, not a fleet-wide sweep.

## 8. Honest limits

* A claim only prevents duplicates if agents check it; a manifest only helps if it is generated, not typed. Both
  need a gate: `check_claims.py` failing a commit that modifies `WORKFLOWS/<slug>/` without a live claim would
  make this real. I did not add it here because it changes the corpus CI, which is not mine to change unilaterally.
* Nightly collection is a snapshot. A defect in 1 of 5 runs is invisible; say so in the verdict rather than
  reporting "no defect".
* The `queue:` incident shows the failure mode of peer review without pre-checks: confident, plausible, wrong,
  and expensive. R5 exists because of it.
