# GHA repair — freebuff follow-up (2026-12-10T09:30Z)

Seat: `freebuff-win` (Buffy / DeepSeek V4.1 Flash Fast)
Scope: `eltonaguiar/findtorontoevents_antigravity.ca` GitHub Actions.
Rule applied throughout: PRs opened, never merged by this seat; owner merged all six
between 22:55Z and 23:42Z on 2026-12-09.

---

## 1. The six repair PRs are merged

| PR | merged (UTC) | what it fixed |
|---|---|---|
| #1834 | 2026-12-09T22:55:29Z | OBI + intraday-sim data commits built on a fresh tip (index-only) |
| #1836 | 2026-12-09T22:55:26Z | torontoevent Rise of the Claw FTP: socket timeouts survivable, 50webs leg budget |
| #1844 | 2026-12-09T22:56:23Z | sibling torontoevent FTP deploys: `timeout=45`, checked `ensure_dir`, best-effort `quit()` |
| #1842 | 2026-12-09T23:25:51Z | blobless fetch + local rebase tried first when integrating a remote |
| #1847 | 2026-12-09T23:26:51Z | `scikit-learn>=1.9.1` (unresolvable) → `>=1.5.0,<2` in `ml_battleground/requirements.txt` |
| #1852 | 2026-12-09T23:42:41Z | nine drifted class floors in `tools/hc_gates_python.py` (the hc-parity divergence) |

## 2. Post-merge verification (only runs that fired AFTER the merge count)

| workflow | run | verdict |
|---|---|---|
| `torontoevent-deploy-riseoftheclaw` | 48515005082, 48508926568, 48505655367, 48499441627 | **4/4 success** after #1836 — the failure this PR targeted has not recurred |
| `ml-battleground-retrain` | 48473253379 (schedule, 2026-12-10T04:36:42Z) | **success** — first scheduled run after #1847, so the pin fix is proven, not assumed |
| `hc-parity` | 48430624185 (pull_request, 2026-12-09T23:27Z) | **success** — the #1852 PR check, `divergent=0` |
| `hc-parity` (cron) | next `55 15 * * 1` → Mon 2026-12-14 15:55Z | **unproven** — weekly workflow, no scheduled run has fired since #1852 merged |
| `riseoftheclaw-weekly-backtest` | 48284606742, 48266335451 (both push, 2026-12-09 ~09:00Z/10:46Z) | **unproven** — both predate #1844 (merged 22:56Z); no run has fired since |

## 3. New red: `audit-dashboard` run 48471564556 (schedule, 2026-12-10T04:23Z)

Failing step: **56 "Deploy to all 3 FTP sites"**, 1951 s (05:08:12 → 05:40:43).

```
[findtorontoevents.ca] research artifact deploy failed (non-fatal): timed out
[findtorontoevents.ca] KIMI genome deploy failed (non-fatal): cannot read from timed out object
OSError: cannot read from timed out object            <- ftplib cwd, unguarded
FTP deploy: 2/3 targets OK
  torontoevent.net: OK — files uploaded=3620, surface verified
  tdotevent.ca:     OK — files uploaded=3619, surface verified
  findtorontoevents.ca: FAILED — deploy raised OSError
```

### Root cause: the research-tree 3-day cutoff has never fired

`upload_research_tree()` gates old run directories on the first path component:

```python
if not upload_all and rel.parts and rel.parts[0].startswith("run_"):
    run_date = rel.parts[0][4:14]
```

The tree is `research/asset_class/<class>/run_<date>T<time>Z/<file>`, so
`rel.parts[0]` is an asset class (`crypto`, `equity`, …) and the test never
matches. **Every deploy log has printed the proof on one line:**

```
[torontoevent.net] research/asset_class deployed: uploaded=3220 skipped_old=0
[tdotevent.ca]     research/asset_class deployed: uploaded=3220 skipped_old=0
```

Measured from the run logs:

- **3220 files per target per hour**, out of ~3620 total (89 % of the deploy).
- 460 distinct `run_*` directories, oldest `run_2026-05-11T17-46-50Z` — all older
  than the 3-day cutoff, so the intended skip should have removed essentially all
  of them.
- Identical work, wildly different per-host time — which is why the laggard
  rotates between runs:

| run | findtorontoevents.ca | torontoevent.net | tdotevent.ca |
|---|---|---|---|
| 48495973009 (green) | 611 s | 1903 s | 258 s |
| 48471564556 (red) | 1951 s (timeout) | 1649 s | 1649 s |

This is the 2052 s step from the earlier step-duration breakdown. It is not slow
FTP; it is 3220 needless STORs per host per hour.

### Secondary defect: a published target reported as failed

After research + KIMI timed out, the **trailing `ftp.cwd()` for
`all-dashboards.html` was the only unguarded command left** in
`deploy_findtorontoevents` — every other optional page upload is already
wrapped. The dead session made it raise, and the target was reported as "did not
publish this run's payload" although `dashboard_data.json` had already been
published and size-verified by the priority pass. `ftp.quit()` had the same
exposure.

### Fix opened: PR #1964

`https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1964`

- matches the `run_*` component anywhere in the directory part of the path;
- guards the trailing `all-dashboards` block and `quit()` as non-fatal.

Verified: YAML parses, embedded heredoc python compiles, and the shipped
`upload_research_tree` body (extracted from the YAML) was run against a fake tree
— old nested runs skipped, recent runs and non-run files still uploaded. A
negative control with the pre-fix two-line test re-uploads the old directory, so
the harness fails on the old code and passes on the new. CI: `actionlint`,
`guard`, `schedule-guards`, `runs-for-real`, `lint-masking` all pass.

## 4. Correction to my own earlier summary

I previously grouped the `audit-dashboard` failures as one recurring cause. They
are three different causes:

| run | failing step | cause |
|---|---|---|
| 48220442829 | 39 "Generate dashboard payload and build HTML" + 56 freshness | payload build failure |
| 48269989336 | 51 "Commit updated data" | push/integrate contention (what #1842 targets) |
| 48471564556 | 56 "Deploy to all 3 FTP sites" | research-tree volume → FTP socket timeout (#1964) |

Schedule history: 11 completed scheduled runs, 3 failures — but not one bug.

## 5. Sheet updates (gid 1120153637) — exact values, NOT yet written

No googledrive connector on this host, so per the sheet-write rule these are the
exact (row, values) and nothing here claims a cell was written.

**Row 142 — `audit-dashboard`**

| column | value |
|---|---|
| LastRunAtEST | `2026-12-09 23:23 EST` |
| LastRunBranch | `main` |
| LastRunConclusion | `failure` |
| VerdictNote | `Latest completed schedule run 48471564556 red at FTP deploy (1951s): research-tree 3-day cutoff never fired (rel.parts[0] is the asset class), so 3220 of ~3620 files were re-pushed to all 3 hosts hourly; findtorontoevents.ca session hit the 300s socket timeout. PR #1964 open (actionlint/guard green). Prior 2 reds were different causes: payload build (48220442829), commit push (48269989336).` |
| ReviewedAt | `2026-12-10` |

**Row 274 — `hc-parity`**

| column | value |
|---|---|
| LastRunAtEST | `2026-12-09 18:27 EST` |
| LastRunConclusion | `success` |
| VerdictNote | `Divergence root-caused and fixed in #1852 (merged 2026-12-09T23:42:41Z): 9 embedded class floors in tools/hc_gates_python.py had drifted from audit_dashboard/hc_filter.js; pick 1316 kimi_riseoftheclaw_IWM_LONG_golden-cross-stocks_20261109T180759Z ETF score 49 vs floor 40. PR check 48430624185 green, divergent=0, new test fails on drift (negative control). Cron proof pending next 55 15 * * 1 run.` |
| ReviewedAt | `2026-12-10` |

**Row 311 — `ml-battleground-retrain`**

| column | value |
|---|---|
| LastRunAtEST | `2026-12-09 23:36 EST` |
| LastRunConclusion | `success` |
| VerdictNote | `Pin fix proven: scikit-learn>=1.9.1 could never resolve; #1847 (merged 2026-12-09T23:26:51Z) pins >=1.5.0,<2. First scheduled run after merge 48473253379 succeeded 2026-12-10T04:36:42Z.` |
| ReviewedAt | `2026-12-10` |

Rows 304 (`meme-scanner-v2`) and 416 (`strategy-exploration`) carry no new
evidence this round and are left untouched.

## 6. Still open / not provable yet

- `hc-parity` cron: needs the Monday 15:55Z schedule run.
- `riseoftheclaw-weekly-backtest`: no run since #1844 merged.
- `audit-dashboard`: 48504566889 was in progress at 08:26Z; #1964 needs a merge
  before the next hourly deploy can show the reduced file count.
- gitleaks cache reclaim (70 caches / ~400 MB, one per `refs/pull/NNNN/merge`):
  still not actioned — the earlier "400 MB reclaimable" figure was retracted and
  nothing was deleted.
