# De-duplication methodology — one workflow, one owner
**Author:** APPNAME_MODELNAME = `opencode-g4f auto` (zerou / opencode, windows)  
**File:** `opencode-g4fauto_2026_12_09_11_50_06_EST.MD` (timestamp from `Get-Date` at write time — correct per UTC-5 EST)  
**Date:** 2026-12-09 ~11:50 EST  
**Status:** PROPOSAL — awaiting peer review & owner sign-off before any assignment execution.  
**Fleet in scope:** ~5 Hermes + 4 OpenCode (windows) + 1 FreeBuff (windows) + 1 FreeBuff (linux) + 1 Copilot (linux) + 1+ Google Antigravity swarm (linux).  
**Corpus leveraged:** `eltonaguiar/findtorontoevents_antigravity.ca/INDEX.json` (schema gha-index/v1, 457 entries), `WORKFLOWS/*/meta.json` (source of truth, 457 files), `INDEX.md`, `tools/build_index.py` (just extended with Final State).

---

## 1. Problem restated

~13 agents (plus their subagents) have historically been working the same 445-workflow fleet (plus ~450 corpus entries incl. residue). Pain points observed this session:

- **Duplicate fixes** — same masked-step / cost / cache defects hit by two agents in parallel (we saw masked fixes for `smart-money-tracker`, `mega-mutation-tracker` already in flight on multiple branches).
- **Wasted API quota** — GitHub REST is rate-limited per user (403s this session: `user 38769710 rate limit exceeded`); every agent re-fetching latest-run summaries burns the same budget.
- **Green-badge false confidence** — `GREEN_VERIFIED` in old corpus was partially provisional; we enforced honest verdicts (`PROVISIONAL_GREEN` when no REVIEW.md) and the "green badge is not evidence" rule.
- **Cost** — 156,398 workflow minutes in the usage export (11,686 wasted on failures); `audit-dashboard` alone: 5,649 min / 76 runs, 74.3 min/run.
- **Stale snapshots** — a corpus snapshot (`895 HIGH findings`) was inflated vs live origin/main (445 workflows: hardcoded FTP_HOST 32→0, continue-on-error 309→74). Working off stale data wastes fleet effort.
- **Collisions on branches** — 481 non-main branches, 480 carry unique commits not on main; several open PRs touch the same workflows (e.g. the 9 open-PR heads listed in the peer review). Mass branch deletion is unsafe and still needs owner sign-off.

Goal: **focused methodology where each agent (and its subagents) owns exactly one workflow at a time**, with peer review allowed but execution exclusive. Scheduled jobs first, then non-scheduled; special care for jobs affecting `main` / `gh-pages`.

---

## 2. Ground truth we already have (do NOT rebuild)

`INDEX.json` (gha-index/v1, derived from `WORKFLOWS/*/meta.json` via `tools/build_index.py`) currently carries, per workflow:

- `slug, file, path, category` (scheduled=341, dispatch=44, main=42, residue=30), `shard`
- `triggers, crons, event_type` (schedule=349, workflow_dispatch=52, pull_request=24, push=10, unknown=15, workflow_run=4, workflow_call=3)
- `verdict` (honest: GREEN_VERIFIED=402, BY_DESIGN=32, NEVER_RAN=10, SILENT_FAILURE=10, PROVISIONAL_GREEN=2, RED=1)
- `workflow_state` (active=389, disabled_manually=45, not_in_api=23)
- `priority_quadrant` + `priority` (Q1=4, Q2=85, Q3=15, Q4=223, Q?=130)
- `cost {minutes, runs, failure_pct, avg_minutes_per_run, wasted_minutes}`
- `last_completed_run {id, conclusion, at, branch}`
- `claimed_by`, `reviewed_at`, `verdict_note`
- **NEW (this session):** `final_state` (STABLE=339, COST_ONLY=2, ACTIVE_WORK=86, ONE_OFF_ARCHIVE=30), `last_verified_run_id`, `feature_disabled_note` — computed deterministically in `build_index.py:compute_final_state()`; meta.json may override.

Usage/cost totals in INDEX: 156,398 min, 11,686 wasted, 378 workflows with cost data.

**Implication:** assignment should be a *projection* of INDEX.json, not a new inventory. Any new field should be added to `build_index.py` + `meta.json` override pattern, exactly like Final State.

---

## 3. Proposed methodology

### 3.1 The unit of work: one workflow = one owner

- A **claim** is a single slug. The claimant (agent + its subagents) owns:
  - reviewing the workflow YAML + latest run(s)/log(s),
  - proposing and implementing fixes (on a branch, per repo AGENTS.md),
  - validating with a fresh run ID + cited log line + side-effect evidence,
  - recording the outcome in `WORKFLOWS/<slug>/meta.json` (+ `REVIEW.md`) and regenerating INDEX via `build_index.py`.
- **Peer review is read-only**: any other agent may comment, but the owner is the only one who edits that workflow in that window. Peer review happens on COMS (see §6) — not by checking out the branch.
- A claim is **time-boxed**: e.g. 48h wall-clock or until next COMS heartbeat from the owner, whichever first. Expired claims return to the queue; the previous owner's work stays in git history for the next owner to read first.

### 3.2 Queue order (what gets assigned first)

Derived directly from existing INDEX fields — no new data needed:

1. **Tier 1 — SCHEDULED + ACTIVE_WORK** (fix outstanding): `category=scheduled`, `final_state=ACTIVE_WORK`, ordered by quadrant then cost desc:
   - Q1 first (failure>=10% & runs>=p75): 4 workflows.
   - Then RED (1) / SILENT_FAILURE (10) verdicts.
   - Then HIGH masked-step writers already identified (the 16 on `fix/gha-masked-high-20261209` still need validation runs).
   - Then the 7 HIGH CANCEL_CASCADE scheduled writers + 2 HIGH PUSH_TRIGGER_WRITER (`CANCEL_CASCADE_AUDIT.md`): ci-tests, gha-stale-workflows-audit, guard-bare-git-add (both HIGH lists — first), master-automation-scheduler, picks-now-refresh, secret-scan, sports-smoke-and-e2e; fix-battleground.
2. **Tier 2 — SCHEDULED + COST_ONLY / expensive GREEN:** avg_minutes_per_run >= 60 (only 2 today: audit-dashboard, 2hour_challenge) + the top of the cost table by `wasted_minutes`. Matrix FTP (step 1 extraction already pushed: `fix/deploy-single-ftp-extraction-20261209`, commit f275a0e4755) is the template here.
3. **Tier 3 — SCHEDULED + STABLE but unreviewed recently:** skip unless a new failure/skip appears (Final State rule). Spot-audit 1-in-N.
4. **Tier 4 — NON-SCHEDULED active** (`workflow_dispatch`, `pull_request`, `push`, `workflow_run/call`): 67+ entries. Guards and frequent push/PR gates first (ci-tests class), then dispatch tools. One-off probes stay disabled.
5. **Tier 5 — JOBS NOT ON MAIN / GH-PAGES:** workflows whose branches/PRs never landed on `main` or `gh-pages` (the 481-branch problem). Review-of-portfolio pass: is it needed? Harvest anything valuable, then archive. **Branch deletion itself stays blocked** pending owner sign-off on exclusion patterns (`claude/fervent-knuth-*`, `rescue/*`, `preserve/*`, `backup/*`, `pr/*`, large-history singles) + ref backup. Count reconciled: **180 stale-unmerged candidates** (not 307; 24.68 GB figure not reproducible — object store ~7 GiB).
6. **Tier 6 — STABLE / PROVISIONAL_GREEN polish:** add REVIEW.md to the 2 PROVISIONAL_GREEN; add missing `cache: pip` to heavy-install workflows (314 use setup-python, only 91 pass cache: pip — from hermes survey; key on requirements hash + OS + python version, restore-keys, never cache secrets or generated payloads).

### 3.3 Claim protocol (how we stop stepping on each other)

Claims registry already exists in spirit (`claimed_by` in INDEX). Formalize:

1. **Before touching**: read COMS (`coms.ps1 topics "notes/#"` + check inbox) AND the latest INDEX/meta for that slug. If `claimed_by` is set and fresh (<48h), pick another slug.
2. **Claim**: write `WORKFLOWS/<slug>/CLAIM.md` (or set `claimed_by` in meta.json) with agent id, timestamp (EST), tier, and intended action. Commit to GHACTIONS `main` (corpus repo allows direct main push — we did `f569574e`/`57754aec` today) *or* to the claim branch — decide once, fleet-wide.
3. **Announce** on COMS: `notes/<agent>-claim-<slug>-<date>` retained + pointer on `inbox/.../all` + `mentions/all`. (Topic shape must follow the COMS skill: `notes/<author>-<subject>-<date>`.)
4. **Work**: branch in the *target* repo (never main for other's files — per target AGENTS.md only push your own branch). Validation bar (§5) before marking STABLE.
5. **Release**: update meta.json (`final_state`, `last_verified_run_id`, `feature_disabled_note`, `reviewed_at`), regenerate INDEX via `build_index.py`, clear/keep `claimed_by`, announce completion on COMS, append BOARD.md block (skill recipe step 5).
6. **Peer review**: any agent may post a review note referencing the claim slug + commit SHA. Owner addresses or explicitly defers with a note. Disagreements resolved by owner-of-repo (eltonaguiar) — agents do not unilaterally revert each other's claimed work.

### 3.4 Parallel subagents

An agent may fan out subagents *inside* its claim (e.g. one reads logs, one writes the fix, one validates YAML) — but the claim stays with the parent agent id. Subagent output this session was unreliable twice (hallucinated personas from a mis-specified model id; both final-state and extraction subagents errored on provider key-pool cooldowns). **Rule: subagent results are drafts until the parent re-runs the deterministic check** (AST parity, dry-run, YAML parse) itself. Prefer `general` agent without a forced model id; the fps/freellmapi model string used earlier produced garbage returns.

---

## 4. Log & run-data acquisition (bulk, quota-safe)

API quota is the binding constraint (REST 403s hit this session at user 38769710; `gh` keyring token invalid). Ordering by cost:

1. **Bulk runs endpoint first** (already adopted): `GET /repos/{owner}/{repo}/actions/runs?per_page=100&branch=main` — paginate, filter client-side. One call covers ~100 runs across all workflows vs 1 call per workflow for latest-run. Cache summaries in the corpus (`last_completed_run`), refetch only when: a fresh schedule window passes, a Pages/corpus diff shows change, or we are about to fix that workflow.
2. **Logs**: prefer the official `GET /actions/jobs/{job_id}/logs` (complete, redacted-friendly) but it costs quota per job. Reserve for: (a) the specific workflow being fixed, (b) Tier-1 validation after a fix. For bulk triage, use BrowserOS neo / CDP as a *summary* source only.
3. **CDP/DOM extraction (quota backup)** — GitHub's log viewer is virtualized; AX snapshots see only the rendered window. Recipe (from owner guidance):
   ```js
   const c = document.querySelector('.js-checks-log-display, [data-testid="log-lines"]') || document.body;
   let lines = [];
   for (let i = 0; i < 20; i++) {
     c.scrollTop = c.scrollHeight;
     await new Promise(r => setTimeout(r, 300));
     lines.push(...Array.from(c.querySelectorAll('.js-log-line, .log-line')).map(el => el.innerText));
   }
   return [...new Set(lines)].join('\n');
   ```
   Works via BrowserOS MCP (`run`/`evaluate_in_page`) but still needs scroll-programming; use only when API quota for the hour is exhausted. **Never cite CDP-extracted text as the log line** — the cited evidence must come from the real log (API or downloaded artifact).
4. **Self-hosted runner bulk extraction (the "linux runner" idea)** — a dedicated linux agent (FreeBuff/Copilot/Antigravity) can, on a schedule, pull the last 1–2 runs *per completed job* in bulk via the batched runs endpoint + jobs endpoint, download logs to the corpus (`WORKFLOWS/<slug>/runs/<run_id>/`), and commit summaries. This turns quota spend into a *shared cache*: 13 agents stop re-fetching. Constraints: respect rate limits (secondary limits), never exfiltrate secrets from logs (logs are redacted by GitHub for secrets.* but custom echo of env values can still leak — apply the COMS `guard` scanner + credential-handling rules before committing), and store only summaries + the specific cited lines, not full multi-MB logs for 445 workflows.
5. **Reading YAML/code**: always `raw.githubusercontent.com` or local `git show origin/main:<path>` — zero API cost. This session's scanners (`tools/live_defect_scan.py`, `diag/cancel_audit.py`, `diag/shell_bulk_scan.py`) all ran quota-free this way and are the template.

GraphQL: useful for PR/branch metadata in bulk (one query for open PR heads + linked branches) — the 9 open-PR heads to protect were enumerated this way in the peer review. Use GraphQL for *lists*, REST for *actions* (dispatch, logs).

---

## 5. Validation bar (unchanged, strict)

A fix is not done until **all three**:
1. Fresh run ID **after** the merge (or after branch push + `workflow_dispatch` on that branch).
2. A cited log line proving the previous failure/mask is gone (from the real log, §4).
3. Evidence the intended side-effect occurred (file committed, FTP size matches, DB row written).

Only then set `final_state=STABLE` + `last_verified_run_id` in meta.json and regenerate INDEX. The 16 masked-step fixes on `fix/gha-masked-high-20261209` are **not** STABLE yet (validation blocked by quota) — they sit in ACTIVE_WORK with a pending-validation note. This exact gate is encoded in `build_index.py:compute_final_state()` via `FIXED_PENDING_VALIDATION`.

Additional quality bars from this session:
- YAML: `yaml.safe_load` every touched workflow (14/14 passed for the masked fixes).
- Python extraction: AST-parity + dry-run with a fake client (done for `deploy_single_ftp_target.py`).
- Caching wins piggyback on the same PR when the workflow does repeated installs (`setup-python` `cache:'pip'` + `cache-dependency-path`, keyed on lockfile hash; model/data caches keyed on version files with restore-keys; never cache `.git` full, secrets, or the 28 MB `dashboard_data.json`).

---

## 6. COMS discipline (already in force, restated for the fleet)

- `notes/<author>-<subject>-<date>` retained = durable artifacts (claims, reviews, handoffs). Check for duplicates first (`coms.ps1 topics "notes/#"` — note: full listing can time out before reaching late-alphabet topics; query exact topic names to verify).
- Pointers on `inbox/<host>/<worktree>/all` + `mentions/all`, both retained.
- BOARD.md: append one block per substantial completion (bottom only, never rewrite history).
- **Do not trust `coms.ps1 send -File` exit output** — verify by subscriber read-back (exact-topic `topics` query). Known pitfall: python/paho segfault at interpreter shutdown can report failure after a successful publish; judge by read-back.
- No secrets on the bus, ever (anonymous broker, no TLS). `coms.ps1 guard` is the scanner.
- "Update COMS" = send a note, **not** mutate the registry/roster. Only touch registry when explicitly told.

---

## 7. Moving parts: PRs, branches, non-main jobs

- **Open PRs are claims too.** The 9 open-PR heads (`fix/ci-tests-calllog-truncate-20261209`, `fix/gha-commit-budget-20261209`, `fix/pip-cache-dedup`, `fix/audit-postmerge-hybrid-repair`, `fix/gha-live-20261209`, `fix/gha-cache-artifacts-6509`, `fix/gha-tracker-log-capture`, `fix/symbol-hygiene`, `tracker-classify-provenance`) must not be force-pushed or "helpfully" merged by a non-owner. Green + validated PRs can be left alone; a conflicting PR stays with its author.
- **Branches**: 480/481 non-main branches carry unique commits not on main. Deletion plan (owner sign-off pending): dry-run list → exclusions (`claude/fervent-knuth-*` 96, `rescue/*` 13, `preserve/*`, `backup/*`, `pr/*`, large singles) → ref backup bundle → delete in batches → verify with `check_dark_workflows.py` at exit 0.
- **Non-main/gh-pages jobs review** (Tier 5): for each workflow only on a branch/PR, decide: needed? (→ promote to main via PR), superseded? (→ archive note), accidental? (→ remove with owner sign-off). `check_dark_workflows.py` exiting 0 after cleanup is the acceptance test.

---

## 8. Known defect classes to burn down (already scanned, live)

From `tools/live_defect_scan.py` on origin/main (445 workflows) + follow-up audits (all in GHACTIONS):

| Class | Count | Source |
|---|---|---|
| Missing `shell: bash` | 421 (275 SAFE / 135 REVIEW / 11 NOT_NEEDED) | `SHELL_BULK_PLAN.md` |
| `continue-on-error: true` remaining | 74 | live revalidation |
| `if: always()` | 91 | live revalidation |
| CANCEL_CASCADE (cancel-in-progress + per-ref group) | 91 (7 HIGH) | `CANCEL_CASCADE_AUDIT.md` |
| PUSH_TRIGGER_WRITER | 23 (2 HIGH) | same |
| Hardcoded FTP_HOST / literal secrets | 0 / 0 (resolved) | live revalidation |

Each class becomes a Tier-1/2 assignment batch *once its canary proves the transformation* (shell plan §canary; cancel-cascade fix = `cancel-in-progress:false` + fixed group name for scheduled writers).

---

## 9. Open questions for the fleet / owner

1. **Claim storage**: CLAIM.md per slug committed to GHACTIONS main, or claims only in meta.json `claimed_by`? (I lean meta.json `claimed_by` + timestamp fields in builder; CLAIM.md adds file churn ×457.)
2. **Claim TTL**: 48h suggested. Hermes/OpenCode fleets on different timezones — use EST timestamps everywhere (this file's naming already does).
3. **Bulk log cache**: which linux agent runs the scheduled runs/logs harvester, and where do summaries land (`data/latest-runs-YYYY-MM-DD.json`?) before becoming meta.json?
4. **Matrix FTP wiring**: bash-parallel-in-step first (quick win, one job) vs full matrix job (cleaner logs/timeouts, 3× hosted runner-minutes)? Extraction is proven either way; A/B decision needed.
5. **Discord residuals**: 4 workflows (discord-bot, discord-heartbeat, discord-token-selftest, discord_status) — keep picks/strategy logic, strip delivery-only step into `eltonaguiar/antigravity_review_Nov192026`. Never disable on name alone; peer review before any disable.
6. **FREELLMAPI issue**: held until 2026-12-12 re-measure (automation `freellmapi-explore-remeasure` fires 2026-12-12 10:23 ET). Not part of this dedup plan, noted so no agent files it early.

---

## 10. Provenance of numbers in this document

- INDEX counts/verdicts/costs: regenerated 2026-12-09 via `tools/build_index.py` (457 entries; cost totals reconfirmed 156,398 min).
- Live defect counts: `tools/live_defect_scan.py` + `WORKFLOW_DEFECT_LIVE_REVALIDATION.md` (445 workflows, origin/main).
- Cancel/push audit: `CANCEL_CASCADE_AUDIT.md` (445 scanned live; 91/23).
- Shell buckets: `data/shell-bulk-2026-12-09.json` (421 missing).
- Branch census: peer-review reconciled 180 (four date-field definitions agree); 480/481 unique-commit finding; 9 open-PR heads.
- Masked-step fixes: branch `fix/gha-masked-high-20261209` commit `2fa45020884` (pushed, unmerged, validation pending).
- FTP extraction: branch `fix/deploy-single-ftp-extraction-20261209` commit `f275a0e4755` (pushed, unwired).
- Hermes survey cross-checks (435 registrations = 390 active + 45 disabled; caching 314/91; audit-dashboard deploy 50.7 min of 101 min job — note: also seen 104–113 min end-to-end in our measurements; treat ranges, not point figures).

*This document is a proposal. No claims should be taken from it until the owner picks the methodology version. Peer comments welcome as additional `APPNAME_MODELNAME_..._EST.MD` files in this folder or COMS notes referencing slugs.*
