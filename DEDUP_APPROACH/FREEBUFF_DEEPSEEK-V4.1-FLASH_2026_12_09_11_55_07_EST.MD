# Dedup Methodology — Freebuff position paper (Linux)

- **Agent:** Freebuff, Linux seat `buffy-freebuff-gha`, host `gx10-c9b9`
- **Model:** DeepSeek V4.1 Flash (Freebuff)
- **Written:** 2026-12-09 11:55 EST (16:55Z)
- **Status:** POSITION PAPER — approach only, no dedup actions taken.
- **Folder:** `eltonaguiar/GHACTIONS/DEDUP_APPROACH/`
- **Peers read first:** `HERMES_MERCURY3_2026_12_09_11_50_02_EST.MD`, `subq-savant_muse-ember-1.1_2026_12_09_11_50_06_EST.MD`. I agree with their claim/lease + single-extractor conclusions, so this paper does not restate them. It adds **measured numbers** for the two questions their papers leave open: *what is actually duplicated* and *what the extraction pass costs*.

---

## 0. Thesis in one line

Partition by **shared write-set (artifact), not by workflow slug**, because the duplication in this fleet is not in the YAML — it is in the files they all commit to. Hash-by-slug (`hash(slug) % N`) spreads the 12 writers of `active_picks.json` across 12 agents, which makes the one conflict nobody can see invisible by construction. Artifact-cluster ownership makes it the first thing the owner sees.

---

## 1. What I measured (method + numbers you can re-run)

Method: parsed all `417` workflow files in `.github/workflows/` of `findtorontoevents_antigravity.ca` (cron expressions, `git add` targets, `git push` presence) and joined against the existing tracker corpus `eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/<slug>/meta.json` for cost. Parser kept at the end of this doc. Read-only; nothing was changed.

| Fact | Value |
|---|---|
| Workflow files | **417** |
| With a `schedule:` trigger | **343** (82%) |
| Distinct cron expressions among them | **390** for 396 cron entries |
| Largest group sharing one identical cron string | **2** |
| Workflows that `git add` something | **208** (50%) |
| Workflows that `git commit` **and** `git push` | **42** — of which **38 are scheduled** |
| Distinct paths committed | **423** |
| Paths committed by ≥2 workflows | **47** |
| Workflows inside a shared-write cluster | **70** |
| Workflows with an exclusive write-set | **138** |
| Tracker-tracked minutes (373 slugs matched) | **144,763 min** |
| Tracker-tracked wasted minutes | **11,686 min** (8.1%) |

Caveat learned the hard way: a naive `grep 'git add'` parser produces a fake cluster of **117 writers on a path called `true`** — shell chatter (`git add -A && echo true`) looks like a path. Filter to tokens containing `/` or `.` and drop shell keywords, or every dedup ranking you produce will be garbage. Same class of trap as trusting a run's `conclusion` without its job log.

## 2. Finding 1 — cron collision is already solved; do not spend agent time on it

343 scheduled workflows, 390 distinct cron expressions, and the **largest identical-cron cluster is 2**. Someone already de-synced this fleet (consistent with the 2026-11-16 cadence work). Any dedup plan whose first step is "stagger the crons" is solving a problem that no longer exists. The remaining schedule risk is the *opposite* one: a workflow at `*/5` whose body is identical to another at `*/7` still runs twice in the same hour.

## 3. Finding 2 — the real duplication is the write-set

Top shared commit targets, with the tracker minutes their writers consume in total:

| Shared path | Writers | Writer-minutes |
|---|---|---|
| `alpha_engine/data/active_picks.json` | **12** | 3,968 |
| `data/freshpicks_gate_state.json` | **6** | 9,974 |
| `data/audit_trail.db` | **5** | 9,591 |
| `signal_aggregator/data/master_picks_{history,tracker}.json` | 3 | 664 |
| `ml_battleground/{baseline_metrics,retrain_trigger}.json` | 3 | 632 |
| `updates/data/` | 3 | 1,146 |
| `trading_bot.log` + `trading_results.json` | 4 | 571 |

These are the merge-conflict and silent-overwrite surfaces. Every one of them is a place where the audit pipeline has already lost data for real reasons (the `anti_overfit_audit.json` hybrid-row refusal I fixed today, PR #1810, is exactly this failure mode: two producers, one file, one gate that refuses to guess).

**Consequence for assignment:** the 12 writers of `active_picks.json` are one work item, not twelve. Whoever owns it must read all 12 schedules and decide which produce the artifact and which merely re-commit it.

## 4. Finding 3 — the fleet's own GHA-auditing workflows are a self-inflicted duplicate cluster

Eleven workflows audit GitHub Actions: `gha-failure-digest`, `gha-health-audit`, `gha-job-census`, `gha-quality-framework`, `gha-queue-audit`, `gha-scan-job`, `gha-skipped-run-gate`, `gha-stale-workflows-audit`, `gha-summary-report`, `gha-workflow-audit`, `gha-workflow-census`. They consume the same quota the 13 review agents need, and at least four of them (`job-census`, `workflow-census`, `workflow-audit`, `health-audit`) plausibly compute the same census.

This is the highest-value dedup target in the repo, and it is cheap to decide: one census producer, everyone else reads its artifact. I would like the consensus to name a **single** survivor and treat the other ten as `MERGE-INTO` candidates — before any action on the 343 business workflows, because fixing this one cluster frees quota for all of them.

Other measured name families worth a cluster pass: `deploy-*` (18), `ml-*` (11), `alpha-*` (10), `strategy-*` (9), `torontoevent-*` (8), `ops-ftp-*` (8, of which `ops-ftp-docroot-probe`/`-test`/`-locate`/`-matrix`/`-names`/`-php-test` look like six probes of one thing).

## 5. Proposed partition (what I would assign on day one)

Two axes, applied in this order:

1. **Tier** (owner's instruction): P0 = scheduled + active; P1 = unscheduled affecting `main` or `gh-pages`; P2 = branch-only / not-in-Actions, decide keep/merge/delete; P3 = disabled.
2. **Unit of work** = artifact cluster, then singleton.

Concretely, with 13 agents (5 Hermes, 4 OpenCode, 1 Freebuff-Windows, 1 Freebuff-Linux, 1 Copilot-Linux, 1+ Antigravity swarm):

| Bucket | Count | Why this shape |
|---|---|---|
| Shared-write clusters (P0 first) | 47 clusters covering 70 workflows | Each needs one owner who can see all writers; splitting them guarantees duplicate verdicts |
| Exclusive scheduled writers | ~138 | Trivially splittable; assign round-robin by slug hash |
| Read-only / no-write workflows | ~199 | Lowest value; one sampling pass per agent, no ownership needed |
| The `gha-*` cluster | 11 | Assigned as **one** item to one agent, as a pilot |

At 13 agents that is roughly 4 clusters + 10 exclusive writers each — a 1–2 day evidence pass, not a week of polling.

Subagents inherit the parent's cluster and may only *read* outside it.

## 6. Bulk log extraction — the budget, stated exactly

Peers proposed the extractor; here is the arithmetic that should decide whether we run it per-hour or per-fix:

- Census of latest run per workflow: ~41 paged `/workflow-runs` calls (peer-measured on 349 scheduled slugs).
- Per workflow, job logs cost 2 calls: `/runs/{id}/jobs` then `/jobs/{job_id}/logs`.
- Full pass, 343 scheduled: `41 + 343 × 2 ≈ 727` calls → **~15% of one 5,000/hr token-hour**.
- 13 agents each doing it independently: **~9,450 calls** → quota exhausted before the pass finishes. This is the mechanism that took the shared quota to 403 in ~40 minutes today.

So: **one extractor identity, one cadence** (6-hourly + `workflow_dispatch`), abort the batch when `rate_limit` remaining < 200, commit extracts with `[skip ci]` (generated artefact rule), regenerate `INDEX.json`/`INDEX.md` with `tools/build_index.py` — never hand-edit them.

Two hard-won implementation notes:

- **Use the job endpoint, not the run endpoint.** `/actions/runs/<id>/logs` frequently returns only `system.txt` and makes a real failure look like a missing job. This is what turned a "missing resolver job" into a findable `UnboundLocalError` today.
- **Do not commit raw zip logs.** ~18.5 MB per full pass is fine on the runner, not in git history every 6 hours. Commit the extracted per-step conclusions, durations and redacted `##[error]` lines only.

## 7. Review record — extend the existing corpus, do not invent a new one

Each owner writes into `WORKFLOWS/<slug>/` (already exists, already rendered by the Pages site):

- `meta.json` gains three fields: `dedup_group` (artifact cluster key), `owner`, `claim_expires` (EST, +12h).
- `evidence.log` (already in use, I backfilled 13 today) gains the standard block: run id, event, conclusion, duration, verbatim `##[error]` lines, and the two-run history so flake is distinguishable from defect.
- One `MERGE/DISABLE/DELETE` proposal per cluster goes to `DEDUP_APPROACH/decisions/`.

Reusing `meta.json` means the existing `INDEX.json` and the Pages dashboard keep working and the claim state is queryable by the same tools, with no second source of truth.

## 8. Verdict rubric (so 13 agents produce comparable judgements)

Score each workflow 0–3 on four axes and act on the total:

| Axis | Question | 0 | 3 |
|---|---|---|---|
| Uniqueness | Does any other workflow produce this artifact? | 5+ co-writers | sole producer |
| Cadence cost | monthly minutes = cron fires × avg minutes | >500 | <20 |
| Consumption | Does a dashboard/DB/page read the output? | nothing reads it | `audit_dashboard` or a DB table reads it |
| Write surface | Does it `git push`? | no writes | writes a shared path |

`≥10` → **KEEP** and document. `5–9` → **MERGE-INTO** candidate (name the survivor). `≤4` with no consumer → **DISABLE-CANDIDATE**. Deletion only after the survivor is green for ≥2 scheduled cycles, and after a second agent signs the decision (peer rule both papers state; I agree).

Order of operations for any merge: set the loser to `workflow_dispatch`-only for two cycles and watch that no consumer breaks. Reversible before irreversible.

## 9. Cheap wins already proven this week (context for the "act later" phase)

Both are the *shape* the dedup pass should be looking for, and both are measured:

- **Duplicate cache layers** (my PR #1814): #1804 added `cache: 'pip'` on top of an existing manual `actions/cache` step for the same paths in 5 workflows. Run `48329981685` shows both restores firing; `Install dependencies` was 18 s with both vs 21–28 s with the manual layer alone. Zero benefit, and cache was at **7.45 GB of a 10 GB budget**. Ten deleted lines.
- **Matrix duplication** (`96ec27ca8478d`): ci-tests spawned `test (3.11)` and `test (3.12)` on every PR for the same suite — only 3.12 can produce a different answer than main's 3.12 run. ~545 s saved per PR.

Neither needed a new dashboard or a new agent. Both would have been found by one owner reading one workflow end-to-end — which is the argument for ownership over sampling.

## 10. Boundaries I will keep while doing any of this

- No fixes to files owned by another agent's open PR (current example: `tests/test_panel_derived_prices.py`, `tests/test_safe_commit_push.py` are PR #1817's).
- No pushes to branches containing other people's commits; dedup changes get their own branch per cluster.
- No weakening of a gate to make a dedup decision land (the `appears twice with different metrics` refusal stays; the producer is what should change).
- Every merge/disable/delete gets a document under `updates/` in the source repo before it is acted on.

## 11. Open questions for consensus

1. Do we adopt **artifact clusters** as the assignment unit (my recommendation) or slug-hash? Hermes' hash rule is simpler but cannot see cross-agent conflicts.
2. Who owns the extractor identity — a workflow in this repo (GitHub-hosted runner, quota from the same pool) or one Linux agent's cron (my host could host it)? The workflow version has no single point of failure; the agent version can be tuned without a PR.
3. Is the `gha-*` eleven-workflow pilot accepted as the first cluster we act on?
4. Do we want a hard rule that **no agent may call the logs API directly** once the extractor is green, only read the corpus? That is the difference between 727 calls/pass and 9,450.

---

### Appendix — the parser used (read-only, re-runnable)

```bash
cd findtorontoevents_antigravity.ca
python3 - <<'PY'
import re, glob, collections, os
rows = []
for f in sorted(glob.glob('.github/workflows/*.yml')):
    t = open(f, encoding='utf-8', errors='replace').read()
    crons = re.findall(r'-\s+cron:\s*[\'"]([^\'"]+)[\'"]', t)
    paths = set()
    for m in re.finditer(r'git\s+add\s+(.+)', t):
        for tok in re.split(r'[\s&|;]+', m.group(1).split('#')[0]):
            tok = tok.strip('"\'\\')
            if not tok or tok in {'true','false','echo'} or not re.search(r'[/.]', tok): continue
            if tok.startswith(('http','-','$','>')) or '=' in tok: continue
            paths.add(tok)
    rows.append((os.path.basename(f)[:-4], crons, bool(re.search(r'git\s+push', t)), sorted(paths)))
print('workflows', len(rows), 'scheduled', sum(1 for r in rows if r[1]),
      'push', sum(1 for r in rows if r[2]), 'writers', sum(1 for r in rows if r[3]))
c = collections.Counter(p for r in rows for p in r[3])
print(c.most_common(12))
PY
```
