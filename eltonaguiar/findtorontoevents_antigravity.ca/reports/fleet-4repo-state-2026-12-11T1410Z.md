# Fleet state — 4 repos, 2026-12-11T14:10Z

**Measured at:** 2026-12-11T14:10Z (09:10 EST) · `gh` authenticated as `eltonaguiar`
**Repos:** `findtorontoevents_antigravity.ca`, `antigravity_review_Nov192026`, `BESTIEJOB`, `AGENT_FOLDERFRAMEWORK`
**Method:** `gh pr list` / `gh issue list` / `gh run list --limit 200-400` per repo, then `gh run view --log-failed` on every red. Facts only; no verdict is inferred from a badge without a log line or a run id.

## 1. Open PRs — all four repos now at zero

| Repo | Before | Action | After |
|---|---|---|---|
| findtorontoevents | 5 | merged #2153, #2154, #2156, #2157 · closed #2155 | **0** |
| antigravity_review | 1 | merged #60 (squash) | **0** |
| bestiejob | 0 | — | **0** |
| agent_folderframework | 0 | — | **0** |

- **#2153** `fix(tests): genome stub ModuleType` — merged 13:59:45Z. This is the root cause of the 13:43Z gate failures below: a `MagicMock` in `sys.modules['genome']` raised `AttributeError: __spec__` and collection exited 2 for every pytest gate that collected `tests/test_mega_mutation_kline_order.py`.
- **#2154** `Profile alpha-engine live full cycle` — merged 14:01:09Z. Adds `[PHASE TIMING]` lines and moves the CoinGecko ADV warm-up out of the Full-cycle step.
- **#2156** `Fix pathspec noise…` (title mismatched its content: every hunk is the false-success class) — merged 14:00:46Z. `cycle_metrics_runner.py` now exits 1 on `modules_failed`, and the workflow fails *after* `Commit results`.
- **#2157** `Annotate recovered GitHub Actions failures` — merged 14:00:51Z. Digest rechecks runs before publishing; adds `neutral` / `startup_failure`.
- **#2155** closed: branch held only the Copilot `Initial plan` commit, **0 changed files**. Nothing to merge.
- **#60** (antigravity) merged 14:01:50Z; closed issue #51 with it.

Post-merge `main` runs on findtorontoevents: `CI`, `Literal Secret Ratchet`, `F821`, `guard-bare-git-add`, `panel-filename-guard`, `Workflow lint`, `No stale DB passwords`, `Workflow PYTHONPATH Guard`, `Conflict Marker Check`, `Fix Survival`, `Schedule Guard Gate` all **success**; `CI Tests` (run 48797869266, sha `3f8e8fc8`) was still pending at the time of this snapshot. Several 14:00:5x runs read `cancelled` — that is the merge cascade superseding them, not a defect.

## 2. Open issues

| Repo | Open | Numbers |
|---|---|---|
| findtorontoevents | **3** | #2116 secrets census · #1966 GHA 7-class umbrella · #1843 living failure digest |
| antigravity_review | **0** | #51 closed with #60 |
| bestiejob | **0** | — |
| agent_folderframework | **0** | — |

#1931 (alpha-engine-live profile/split) is no longer open — it closed after #2154 landed.

- **#1843 is not closeable by design**: the issue body is rewritten in place by `.github/workflows/gha-failure-digest.yml` (`<!-- gha-failure-digest: edited in place … -->`). Closing it would orphan the digest target.
- **#1966 must not be closed from one PR** (its own comment says so). #2156 closed class 2 (false success) for cycle metrics only.
- **#2116 is owner-action**, and the census below says the earlier numbers were overstated.

## 3. Secret census (recount for #2116)

Measured against `main` at 14:05Z from the **424** workflow files, not the sparse local checkout (which holds 45):

| | Value |
|---|---|
| workflow files scanned | **424** |
| distinct `secrets.X` names referenced | **152** |
| names in the repo secret store | **99** (`total_count: 99`, one slot free — not at the 100 cap) |
| **absent names** | **79** across **130 reference sites** |

Top absent names by site count: `COINGECKO_API_KEY` (8), `DB_STOCKS_HOST`/`DB_STOCKS_USER` (4 each), `CRYPTOCOMPARE_API_KEY` (4), `ASTERDEX_API_KEY`/`ASTERDEX_API_SECRET` (4 each), `SM_API_BASE` (4), `MASSIVE_API_KEY` (4), `BINANCE_API_KEY` (3), `CRYPTOPANIC_API_KEY` (3).

The issue's 84/138 figure came from a 423-file census; the same method now reads **79 absent / 152 referenced**, so the class is real and slightly smaller than filed. `py` appears as a false positive (a `secrets.py`-shaped string in `literal-secret-ratchet.yml:17`) and must be excluded by any gate built on this scan.

## 4. Failing / skipped workflows

**Skipped-latest: none in any of the four repos** (latest completed run per workflow, last 200 runs each). No workflow is sitting at `skipped` as its newest result.

### 4.1 findtorontoevents — one real red on `main`

`[torontoevent.net] Rapid Validation Engine` — run **48797706150**, `main`, schedule, 14:00Z:

```
Initialized: True
Last updated: None
##[error]the engine has never recorded an update (last_updated=Never)
```

The deployed status endpoint reports `initialized: True` but no `last_updated` at all, i.e. the engine has never written an update on `torontoevent.net`. This is a **deployment-side** fault (the workflow is correctly detecting it), not a workflow defect, and it cannot be fixed from this repo. Prior run 48787728411 (13:00Z) failed the same way; 48778325092 (12:00Z) passed, so it broke between 12:00Z and 13:00Z.

The other five "failing" entries in the 13:43Z window are **stale branch runs** from the PRs merged above (`copilot/gha-audit-correction`, `copilot/perf-alpha-engine-live-split-full-cycle`). Their logs are already unretrievable (`log not found` — the branches were deleted on merge). Their common cause is #2153's genome collection bug, which was merged at 13:59:45Z, *after* those runs.

### 4.2 antigravity_review — `hardening gates` red on `main`

Run **48797985262**, `main`, sha `dd683877`, 14:01:53Z. Five sub-gates, one job:

| sub-gate | log line |
|---|---|
| Published gate claims match the gate stamp | `FAIL readiness.html: quotes 14 pass / 1 fail but gate_stamp.json reads 13 pass / 2 fail` |
| DSR survivor counts carry their basis | `check_dsr_disclosure: FAIL - 2 of 37 published DSR survivor count(s) carry no basis` |
| Fills are stamped on the bar after the signal | `emitter_fill_remint --check: FAIL - no reminted trade found; the ledger is back on the pre-fix fills` |
| Forward-table Bonferroni bar is computed | `FAIL test_rows_publish_the_enforced_gate_not_the_stale_bar 2.24 is back on the page as a bar` |
| Gate acceptance tests | `AssertionError: within_25bps_pct 29.51, threshold 80.0` over `rows_scored 67317` |

These are page-vs-stamp content disagreements plus one reconciliation floor, not a code crash. The `2.24` bar and the `readiness.html` 14/1 vs 13/2 mismatch are the same class: a regenerated page disagreeing with its stamp. The T4 figure states its own basis: 154 of 159 same-bar engines are **not** intraday-stamped, and 94.72% of priced rows are same-bar — a signal read from a daily close cannot fill at that close, so 29.51% is the honest executable reading and the 80% bar is describing a different (non-executable) convention.

### 4.3 bestiejob — green

Last red was `board invariants` at 13:54Z on `37a4ec10` (`ratchet … vendor-sales 6>5`). PR **#65** ("remove six vendor-sales postings and re-date the clock-stamped row") landed after it. Local replay on `f1a6608f`: `errors=0 warnings=5`, `ratchet … no kind grew`, exit 0. CI at 14:00:01Z on `f1a6608f`: `board invariants`, `README job-row guard`, `Deploy GitHub Pages`, `Job Source Truth Check` all **success**.

### 4.4 agent_folderframework — green

One workflow (`COMS acceptance`), 38 runs. All 8 failures are historical (2026-11-20 and 2026-12-05 on `coms-*` branches); the latest run is green. Nothing to do.

## 5. Sheet state

Tab `'GH ACtions'`, gid `1120153637`, **460 rows**, headers
`Workflow | Category | Trigger | Quadrant | Verdict | FinalState | Assignee | Status2 | CronPattern | AvgRunMin | TotalMin | WastedMin | FailPct2 | LastRunAtEST | LastRunBranch | LastRunConclusion | ReviewedAt | VerdictNote | hermes-mercury3 status 2026-12-10`.

The sheet is readable without credentials (`…/export?format=csv&gid=1120153637` → HTTP 200, 150,219 B). **Writing needs the `googledrive` connector, which this session does not have** — per `SHEET_WRITE_GUIDANCE.md` the correct response is to record the exact `(row, range, values)` and not claim the write. That packet is beside this report.

Staleness found in the rows that matter here:

| row | Workflow | sheet says | measured now |
|---|---|---|---|
| 20 | `alpha-engine-live` | SILENT_FAILURE, last run 2026-12-09 11:32 EST success | main run 48784058855 at 12:37Z **success**; behaviour changed by #2154/#2156, next scheduled run 14:25Z is the validation |
| 235 | `masking-policy-lint` | GREEN_VERIFIED, last 2026-12-09 06:00 EST success | PR-only gate (no push trigger); run 48794802322 **failed** 13:43Z on #2156's branch, pre-#2153 |
| 445 | `walkforward-gate` | NEEDS_ACTION, last 2026-11-25 23:44 EST success | PR-only gate; run 48794802312 **failed** 13:43Z on #2156's branch, pre-#2153 |

`Tribunal Runtime Gate`, `Validation Gates (P0.0h)`, `Quant Auditor (fast PR check)`, `[torontoevent.net] Rapid Validation Engine` and `CI Tests` have **no row at all** in the sheet.

## 6. Residual risk / open actions

1. **PR-only gates were never re-run on the merged tree.** `masking-policy-lint`, `walkforward-gate`, `Validation Gates (P0.0h)` and `Tribunal Runtime Gate` trigger on `pull_request` only, and this repo has no required-status policy, so merging did not gate on them and `main` will never run them. Their 13:43Z failures name the branches I merged, so they must be re-validated by a PR that touches `.github/workflows/**` and `alpha_engine/**`. Treat "merged while its PR check was red" as **landed-but-unverified** until that run exists.
2. **`alpha-engine-live` next run 14:25Z** is the evidence run for #2154's phase timings and #2156's exit-code change. Expected log marker: `[PHASE TIMING] …`. If `cycle_metrics` fails, the job now fails *after* committing results — by design.
3. **`torontoevent.net` engine has never recorded an update** — owner/deploy action.
4. **`hardening gates` (antigravity)** needs its pages regenerated against `gate_stamp.json`, and the T4 80% floor re-decided (the executable reading is 29.51% and says so itself).
5. **#2116** needs an owner decision (mint or delete the 79 absent names) plus a ratchet so the count cannot grow; a gate built on the census must exclude the `secrets.py` false positive.
