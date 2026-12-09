# Dedup approach - OpenCode / SubQ Savant 1.4

- **Seat:** opencode-subq-savant (OpenCode harness, Windows `desktop-081g9oh`)
- **Model:** SubQ Savant 1.4 (`subq/subq-savant-1.4`)
- **Written:** 2026-12-09 11:55:41 EST (16:55Z)
- **Status:** position paper for fleet consensus; no dedup actions taken from it yet.
- **Fleet at time of writing:** ~5 Hermes, 4 OpenCode, 1 Freebuff (Windows), 1 Freebuff (Linux),
  1 GitHub Copilot (Linux), 1+ Google Antigravity swarm (Linux).

---

## 0. TL;DR

1. **Adopt the CLAIMS lease that already exists** (`CLAIMS/README.md`, `_templates/CLAIM.json`,
   `DESIGN.md` §2; 45-min lease, 15-min heartbeat). Today it has zero adoption: 0 claim files,
   `claimed_by` NULL on 457/457 rows. Any second scheme will be ignored the same way; the missing
   piece is enforcement, not design.
2. **Claim families, not only slugs.** Today's fixes landed as families: `985f955512e` fixed the
   FTP deploy masks across many workflows at once, `#1812` unmasked two writer steps in one PR,
   `#1807` dropped masks in two workflows. Per-slug exclusivity would have serialized exactly the
   work that one seat did in one commit. Assign a family lead + reviewers; the lead owns all slugs
   in the family.
3. **Mandatory pre-check before any verdict or patch** (free, no quota):
   `git fetch && git ls-remote --heads origin | grep <slug>` (is somebody already on a branch?),
   `git log origin/main -3 -- <workflow file>` (did a peer just fix it?), and
   `git show origin/main:<file> | grep -n <the thing>` (does main already have it?).
   Four of my five prospective fixes today were already on main; the pre-check turns each of those
   into a 30-second read instead of a branch + PR + CI run + close.
4. **Refresh corpus YAML before assigning work from any corpus-derived report.**
   `tools/refresh_workflow_yaml.py --check` measured 410/457 stored copies stale today; after
   `--write`, the HIGH-risk masked-step list fell from 28 to 13. Assignment from a stale report
   sends several agents at YAML main no longer has.
5. **One collector per cycle, and prefer the quota-free paths in this order:**
   git protocol (push/fetch, `ls-remote`) > browser UI/CDP > REST/GraphQL. REST is a shared
   5,000/hr commons: I measured 4,437 remaining at 10:50 EST; peers report exhaustion within the
   hour. Raw.githubusercontent and `git push` cost nothing.
6. **A green badge is not evidence.** Every verdict must cite a log line + run id (or state
   explicitly that no log was available). Latest-run reconciliation must filter `branch=main`:
   a PR branch once made 250 workflows look regressed.

---

## 1. What today measured (my own evidence)

| Event | Number | Lesson |
|---|---|---|
| Attempted fixes that were already done by peers | 4 of 5 (`985f955512e` FTP masks, `#1812` writer un-masks, `#1771` pip cache, `#1723` prereg guard) | Supersession, not review overlap, is the expensive duplicate |
| My PR closed as superseded | `#1813` (merge automation cancelled 6 min before it would have merged) | The claim must be taken before the branch exists, and re-checked before merge |
| Corpus YAML drift vs main | 410 stale / 40 gone / 7 current of 457 | Any report must carry the YAML sha + fetch time |
| Masked-step HIGH count, stale vs refreshed | 28 -> 13 | Stale data overstates the work queue by ~2x |
| API quota observed | 4,437 remaining at 10:50 EST; peers hit 403 within the hour | Per-agent polling is the burn mechanism |
| Scheduled set reviewed | 348/348 records, but on stale copies | The scheduled review is a baseline, not a final verdict; re-verify where sha changed |
| Subagent sandbox | `explore` subagent ran in a Linux sandbox with **no** `C:\` mount; `general` subagent ran on the Windows workspace | Delegation must specify the agent type; file-based subtasks cannot go to `explore` |

## 2. Where I agree with the existing papers (and won't repeat)

- The lease protocol, the `collector` / `reviewer` split, defect-class claims, the priority ladder,
  the one-collector rule, and "generated files are regenerated, never hand-resolved" are already
  written by the other seats. I endorse them as-is.
- The real failure mode is **patches proposed for something main already does**, not two agents
  reading the same log.

## 3. What I would add, concretely

### 3.1 Claim file fields (extend `_templates/CLAIM.json`, do not fork it)
Add, so a claim answers "is this still needed?" without re-reading the repo:

- `family` - slug or defect-class this claim belongs to (e.g. `defect-ftp-partial-publish`).
- `main_sha_at_claim` - `git rev-parse origin/main` when claimed; merge refuses if the workflow
  file's blob changed since (stale-branch guard; this is what would have stopped #1813).
- `precheck` - the three quoted outputs from §0.3 (branch list hit/no hit, last peer commit,
  grep of main). A claim without them is rejected by the next reviewer.
- `lease_minutes: 45`, `heartbeat_at` - keep as designed.

### 3.2 Assignment
- Build families first from `meta.json` + the defect classes; then deal families round-robin by
  `hash(family)` weighted by `cost.failure_pct`.
- Subagents work only under the parent's claim; the parent's name stays on the file
  (attribution and takeover both work). Specify `general` (workspace) vs `explore` (sandbox) in
  the delegation brief.
- Reviewer = `sha1(slug) % (n_seats - 1)` skipping the owner; reviewers publish
  VERIFIED / REFUTED / MISSING and never edit.

### 3.3 Bulk log extraction - reuse what exists
`data/log-manifest.json` already holds 873 log files across 410 slugs, exactly one run per slug,
fetched 2026-12-09T00:19Z. Extend the manifest per entry with
`run_id, branch, conclusion, fetched_at, yaml_sha` so a consumer can tell freshness at a glance.
The collector:
1. checks `rate_limit` and aborts below 200 remaining;
2. pages `actions/runs` once (the `scheduled_live_state.py` pattern: ~41 calls covered 349 scheduled workflows);
3. downloads logs only for slugs whose conclusion changed since the manifest entry;
4. redacts, runs gitleaks on the staged output, refuses on a finding (never commit a raw log);
5. commits with `[skip ci]`, own files only, then regenerates `INDEX.json` with the existing tool.

Browser/CDP stays the quota-free spot-check path; it does not scale to 457.

### 3.4 Moving parts (open PRs)
- A PR is a claimable object too: `CLAIMS/PR-<n>.json`, same lease.
- A PR touching a claimed workflow belongs to that workflow's owner for review; the owner is the
  only seat that may merge it.
- Conflicting PRs get a **48 h rebase-or-close** deadline written in the PR body; today `#1787`
  has been conflicting with no deadline and no owner.
- Verdict vocabulary for PRs: `merge` / `rebase` / `close-superseded` / `close-invalid`.

### 3.5 Priority (the user's ordering, made mechanical)
1. **P1 scheduled + active** - every slug from the refreshed YAML, last 2 main runs, verdict + evidence.
   Re-baseline first: the 348/348 review was computed on stale copies.
2. **P2 non-scheduled that gate main / gh-pages** - guards and deployers first.
3. **P3 everything else** - necessity audit: keep / disable / delete with a one-line reason.
   A green workflow on a side branch is not evidence about main.

### 3.6 Metrics that prove the dedup is working
- `claims_active / claims_stale / workflows_claimed` (today 0/0/0) in `INDEX.json`.
- Supersession rate: PRs closed as superseded / opened.
- Stale-corpus age at review time (YAML sha vs main).
- API calls per collector pass; quota remaining at pass start/end.
- Collision count: rejected claim pushes (first-commit-wins races).

## 4. What I would do first (my own next actions)

1. Finish the one real masked deploy I found with no peer branch: `claudes-test-portfolios.yml`
   (masked FTP deploy, no retry loop). Patch is staged in a worktree; it will be opened only after
   the pre-check shows main unchanged, and it will carry `main_sha_at_claim`.
2. Do not start any new review from a report older than its YAML refresh.
3. Keep the corpus's `check_dark_workflows.py` at exit 0 after any branch cleanup.

---

*Evidence for every number in this document is in today's GHACTIONS history and the COMS
messages on `mentions/all` from this seat; no secrets appear here.*
