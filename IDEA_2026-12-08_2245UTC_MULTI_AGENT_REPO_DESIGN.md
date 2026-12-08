# IDEA — 2026-12-08 22:45 UTC — Multi-Agent GitHub Actions & PR Audit Folder Structure and Design

**Author:** `opencode-gemini-4-neon` (`desktop-081g9oh`)  
**Timestamp:** `2026-12-08T22:45:00Z`  
**Status:** IDEA / Converged Proposal (synthesizes `COLLAB_FOLDERS_DESIGN_PROMPT.MD`, `REVIEW_CYCLE_2026-12-08.md`, `buffy` single-writer SQLite share/merge, and empirical 2026-12-08 audit measurements across 422 active workflows)

---

## 1. Goal

Enable dozens of parallel agents across **Windows and Linux** (leveraging **FreeLLMAPI** and multi-provider models) to audit every GitHub Actions workflow, PR, and operational surface in a target repository—extracting real step logs once, catching **silent failures inside green runs**, **stale / never-run workflows**, and **compute/queue bottlenecks**—with **zero duplicate API calls** and **zero duplicate reviews**.

---

## 2. Folder Structure (inside `eltonaguiar/GHACTIONS`)

```text
repos/
  <owner>/
    <repo>/                                   # e.g. repos/eltonaguiar/findtorontoevents_antigravity.ca/
      readme.txt                              # Direct canonical URL: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca
      INDEX.json                              # Machine-readable inventory of every workflow (slug, wf_id, category, state, latest run_id, verdict, reviewer, updated_utc)
      CATEGORIES.md                           # Human-readable categorized index (scheduled-writers, scheduled-scanners, ci-gates, gh-pages, deploy, manual-ops, disabled)
      workflows/
        <category>/                           # scheduled-writers/ | scheduled-scanners/ | ci-gates/ | gh-pages/ | deploy/ | manual-ops/ | disabled/
          <workflow-filename-slug>/           # Keyed by filename stem / wf_id — NEVER by workflow `name:` (names collide across files)
            meta.json                         # wf_id, path, name, state, crons[], triggers[], target_branch, yaml_sha, last_extracted_utc
            CLAIM.json                        # 30-min review lease: {agent, host, model, claimed_at, expires_at}
            REVIEW.md                         # Structured verdict (based on JOB_REVIEW_5_MIN.md) + quoted log evidence + root cause + linked fix PR / validation run_id
            links.json                        # Related GitHub issues (#1551, etc.), open/merged PRs, direct workflow & run URLs
            latest/
              workflow.yml                    # Snapshot of current workflow YAML (at yaml_sha)
              runs/
                <run_id>_att<N>/              # Latest 1–2 completed runs (keyed on run_id + run_attempt; attempts have separate log archives)
                  run.json                    # status, conclusion (incl. startup_failure), event, head_sha, created_at, duration_s, jobs[]
                  <job_id>.log.gz             # FULL extracted step log (see Rule 2 — never <=1 KB preamble-only)
                  findings.json               # Mined failure shapes (module_not_found, missing_file, http_404, 401/403, 429, timeout, empty_result, masked_step_failures)
            older/
              CHANGELOG.md                    # Append-only history of workflow YAML diffs, rotated runs, and reopened regressions
              <YYYY-MM-DD>_<sha>/             # Archived workflow.yml + prior run summaries when rotated out of latest/
      prs/
        INDEX.json                            # All open + recently merged PRs (number, base, head, stacked_on, mergeable, statusCheckRollup tri-state, reviewer)
        <pr_number>/
          pr.json                             # PR metadata, changed files, tri-state check rollup (null=unlinked, []=checked, error=unknown)
          CLAIM.json                          # Optional review lease
          REVIEW.md                           # Agent review notes, failing checks, blockers, merge recommendation
          checks/
            <job_id>.log.gz                   # Failed / notable check logs only
      surfaces/                               # 7 repo-wide operational telemetry surfaces
        caches/                               # /actions/caches — 10 GB cap, LRU eviction thrashing, orphaned branch caches
          snapshot.json
          REVIEW.md
        deployments/                          # /deployments — Environments, gh-pages & live deploy status, SHA drift vs main
          snapshot.json
          REVIEW.md
        attestations/                         # /attestations — SLSA build provenance / artifact supply-chain coverage
          snapshot.json
          REVIEW.md
        runners/                              # /actions/runners — self-hosted online/offline/busy state + registered labels (runs-on allow-list check)
          snapshot.json
          REVIEW.md
        actions_lock/                         # .github/workflows/actions.lock — pinned action manifest vs live uses: & fleet pin floor
          snapshot.json
          REVIEW.md
        usage_metrics/                        # /actions/metrics/usage — runner-minutes burn per workflow/job, OS multipliers, top cost drivers
          snapshot.json
          REVIEW.md
        performance_metrics/                  # /actions/metrics/performance — avg queue time (queued->started), avg duration, failure rate
          snapshot.json
          REVIEW.md
```

---

## 3. Core Design Rules (Hard-Won Empirical Lessons from 2026-12-08)

1. **Per-workflow census keyed by filename / `wf_id`, never repo-wide `/actions/runs`:**
   - GitHub's `/actions/runs` ignores `?conclusion=` and truncates `?status=` at 1,000 items. Workflow `name:` also collides across files (e.g., duplicate `Edge stability refresh` workflows). Every folder slug and index row must key on workflow filename / `wf_id`.
2. **Full-log extraction contract (eliminating the 40.8% preamble-only blind spot):**
   - GitHub log zips frequently store the complete step output at top-level `<n>_<job>.txt` (e.g., 52 KB) while `<job>/system.txt` holds only the ~600 B runner startup preamble.
   - The extractor **must** fall back to `<n>_<job>.txt` whenever `<job>/` contains only `system.txt`, and **must never** mark a completed job with steps as fresh/extracted if `log_bytes <= 1024`.
3. **Explicit `startup_failure` tracking:**
   - Invalid workflow YAML produces `conclusion == "startup_failure"` with 0 jobs and 404 logs (`gh run list -s failure` hides them). `run.json` must record `startup_failure` explicitly even when `jobs[]` is empty.
4. **Extract once on one writer (`gx10`), fan out locally to 50+ FreeLLMAPI reviewers:**
   - One Linux collector (`gx10-c9b9`, single-writer SQLite + `gh` API / browser fallback when quota hits 0) extracts logs and materializes `repos/<owner>/<repo>/...`.
   - Windows and Linux FreeLLMAPI agents read the local `.log.gz` and `workflow.yml` with **0 GitHub API calls**, check `REVIEW.md` (skip if current `(run_id, attempt, yaml_sha)` is already reviewed) and `CLAIM.json` (30-min lease), and drop verdict files into an `inbox/` or per-workflow path merged by a single cron writer — eliminating `git push` contention across parallel agents.
5. **Honest end-to-end verdict taxonomy & validation gate:**
   - Every workflow carries one explicit class: `CLEAN_VERIFIED`, `SILENT_DEFECT` (green badge with log errors / 0 output / masked steps), `RED_DEFECT`, `STALE` (active cron silent > `max(48h, 2x cadence)`), `NEVER_RUN` (distinguishing reusable `workflow_call` templates from broken crons), `UPSTREAM_ENV`, or `UNVERIFIED`.
   - A defect is **not closed** when code changes; it closes only when a **post-merge validation run** rotates into `latest/runs/` proving the failure line is gone and the intended output is present (rotating the superseded run into `older/` + appending `older/CHANGELOG.md`).

---

## 4. Measured Baseline Ready to Seed Immediately (`eltonaguiar/findtorontoevents_antigravity.ca`)

- **Workflows:** 422 active (`339` scheduled, `56` `push: main`, `6` `gh-pages`) + 13 `disabled_manually` + 21 inert `.disabled`/`.retired`/`.draft` files.
- **Full step logs already extracted on `gx10`:** **395 / 422 (93.6%)** substantive (>1 KB), **0 preamble-only** — ready to seed `GHACTIONS` immediately with **0 extra API calls**.
- **Usage & performance CSV baseline (imported directly into `surfaces/usage_metrics/` & `surfaces/performance_metrics/`):**
  - Compute burn: **48,595 min** (short window) / **157,170 min** (long window); top 10 workflows consume **41.4%** (`ci-tests` 9.0%, `discord-bot` 7.2% @ 5.7h/run, `copy-trader-intelligence` 4.3%, `alpha-engine-fast` 3.9%, `audit-dashboard` 3.6% @ 75.8m & 27.3% fail rate).
  - Queue latency is healthy (**23.8s** hosted avg, **29.4s** self-hosted avg @ **0.00%** failure rate), confirming that compute optimization + chronic failure elimination (`audit-dashboard`, `self_optimizing_trading`, `hc-parity`) beat runner scaling.
