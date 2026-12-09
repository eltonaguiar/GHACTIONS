# GHACTIONS Audit Dashboard Data Integrity Report

**Date:** 2026-12-09  
**Scope:** Verification of claimed run counts, orphan queued runs, masked-steps scanner behavior, and stale hand-typed figures.

---

## 1. Dashboard total_count claims and orphan queued runs

- **index.html (lines 1178-1185)** previously contained hand-typed static numbers that drifted from the corpus: the page claimed "400 active / 354 GREEN_VERIFIED / 341 scheduled / 80 non-scheduled" while `data/workflows.json` reported 407 / 402 / 337 / 70 respectively. The page also reported "non-scheduled active 67" in a second card — **three different answers to one question, none labelled with its basis**. A derived number cannot disagree with its source; the static HTML values are now the no-JS fallback and are overwritten at runtime from `data/workflows.json` (marked `data-derived="1"`).

- **Orphan 'queued' runs** (from conversation context, commit 26766104): 4 workflows with `state=queued` and zero jobs that never clear:
  - `CI`
  - `Verification Tests`
  - `Swarm State Sync`
  - `Multi-Asset Copytrader Scanner v2`
  These were reported with `total_count 67` via `status=in_progress&per_page=1`, but `per_page=100` returns only 17 runs.

- **Log folders discrepancy (416 → 427)**: The dashboard previously claimed "416 log folders" when the measured count was 427. This hand-typed figure has been corrected; the current dashboard and all data files consistently report **427 log folders** (confirmed in `data/artifacts.json`, `index.html`, and `C:\Users\zerou\GHACTIONS\tools\count_artifacts.py`).

---

## 2. masked-steps scanner: `yaml_source` field and GIT_BIN pinning behavior

- **`tools/masked_steps.py` reads from `origin/main` first, then falls back to a corpus snapshot** (lines 31-42):
  - `workflow_lines(path)` attempts `git -C <repo> show origin/main:<path>`. If successful, the YAML source is `"origin/main"` (counted as `live`).
  - If that fails (e.g., git binary unavailable, network error), it falls back to reading `WORKFLOWS/<slug>/latest/workflow.yml` — the **snapshot** (counted as `snapshot`).
  - The output `yaml_source` field (line 119) records: `{"origin/main": live, "corpus_snapshot": snapshot}`.

- **GIT_BIN is pinned** to `C:/Program Files/Git/cmd/git.exe` (line 26). The code includes a warning: "A bare 'git' on this host resolves to a packaged binary that raises WinError 5. Use a real one." This means the scanner's behavior depends on the `GIT_BIN` environment variable; if unset, it uses the pinned Windows Git path.

- **Historical drift**: The audit-dashboard noted "35 masks in the snapshot vs 8 on origin/main", confirming the snapshot drifts from the live tree. The scanner was updated to prioritize `origin/main` reads, but the fallback to snapshot still occurs when git cannot resolve `origin/main`.

---

## 3. Reconcile latest runs: `yaml_source` and API pinning

- **`tools/reconcile_latest_runs.py`** uses `gh api` with `per_page=1` and `branch=main` (line 54):
  ```python
  runs = json.loads(gh(f"repos/{REPO}/actions/workflows/{lw['id']}/runs?branch=main&per_page=1"))
  ```
  The mandatory `branch=main` was added after a prior bug (commit referenced in the script) where reading the latest run from any branch caused 250 workflows to appear regressed — all were on a single PR branch (`fix/ml-retrain-requirements-pin`).

- The script does **not** read from a corpus snapshot for latest-run reconciliation; it queries the live GitHub API per workflow. The `yaml_source` field is not relevant here — this tool updates `meta.json.last_completed_run` based on live API data.

---

## 4. Summary of stale hand-typed figures that have been fixed

| Metric | Previously claimed (hand-typed) | Measured / current | Status |
|---|---|---|---|
| Log folders | 416 | 427 | ✅ Fixed |
| YAML files in corpus | 442 (page) vs 444 (WORKFLOWS/) | 444 | ✅ Derived at load |
| Active workflows | 400 (page) vs 407 (INDEX.json) | 407 | ✅ Derived at load |
| GREEN_VERIFIED | 354 (page) vs 402 (INDEX.json) | 402 | ✅ Derived at load |
| Scheduled workflows | 341 (page) vs 337 (INDEX.json) | 337 | ✅ Derived at load |
| Non-scheduled active | 80 (page) vs 70 (INDEX.json) | 70 | ✅ Derived at load |

All static numbers in `index.html` are now overwritten at runtime from `data/workflows.json` when JavaScript executes; the HTML fallback remains as a no-JS snapshot.

---

## 5. Key file:line evidence

- `C:\Users\zerou\GHACTIONS\index.html:1178-1185` — Derived numbers comment; hand-typed drift documented.
- `C:\Users\zerou\GHACTIONS\index.html:133,155,217,229,562` — Dashboard displays `427` folders, `5,839` logs.
- `C:\Users\zerou\GHACTIONS\data\workflows.json:1-12` — Source of derived counts (341 scheduled, 44 dispatch, 42 main, 30 residue).
- `C:\Users\zerou\GHACTIONS\tools\masked_steps.py:21-23` — Snapshot drifts from live tree; reads `origin/main` first.
- `C:\Users\zerou\GHACTIONS\tools\masked_steps.py:119` — `yaml_source: {"origin/main": live, "corpus_snapshot": snapshot}`.
- `C:\Users\zerou\GHACTIONS\tools\masked_steps.py:26` — `GIT_BIN` pinned to `C:/Program Files/Git/cmd/git.exe`.
- `C:\Users\zerou\GHACTIONS\tools\reconcile_latest_runs.py:54` — `branch=main&per_page=1` API pinning.
- `C:\Users\zerou\GHACTIONS\data\artifacts.json:8,13` — `log_folders: 427`, `rows_with_logs: 427`.
- `C:\Users\zerou\GHACTIONS\AGENT_PROMPT.md:5` — "5,839 gzip logs over 427 folders".
- `C:\Users\zerou\GHACTIONS\tools\count_artifacts.py:8` — Reference to the former "416 workflow folders" drift.