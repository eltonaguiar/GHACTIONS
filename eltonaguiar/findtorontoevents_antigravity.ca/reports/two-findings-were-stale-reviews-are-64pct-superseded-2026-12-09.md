# Two of my own findings were stale — and the review layer is 64% superseded — 2026-12-09 (wakeup 47)

## What I set out to do
Wakeup 46 left a bounded task: take the **38** HIGH-confidence `SILENT_FAILURE` reviews sitting on rows
published `GREEN_VERIFIED` and confirm each flag against its workflow's install step.

## What the triage found: most of them were already fixed
The 38 flags name these modules: `transaction_costs` (3), `yfinance` (3), `fredapi` (2),
`pandas_datareader` (2), `pymysql` (2), `tools` (2), and one each of `alpha_engine`, `ml_gatekeeper`,
`incubator`, `shared`, `requests`, `sklearn`.

Checking each against the **current** workflow file rather than the log:

| flag | current YAML installs it? | verdict |
|---|---|---|
| alpha-engine-fast (`fredapi`, `pandas_datareader`) | **yes** | stale — fixed 2026-12-08 |
| alpha-weekly-validation (`pymysql`) | **yes** | stale — fixed 2026-12-08 |
| now-scanner (`requests`) | **yes** | stale |
| hyro-bridge-regen, ml-battleground-f, enhanced-ml-crypto, torontoevent-backtest-and-deploy | **yes** | stale |
| **validation-gates** (`fredapi`, `pandas_datareader`) | **no** | **live defect** |
| **fx-cost-overlap** (`tools.fx_meanrev_research`) | no `PYTHONPATH` at all | **live defect** |
| **backtest-and-deploy** (`transaction_costs`) | code-level | **live defect, not a workflow fix** |

The repo already documents the peer's sweep in `updates/2026-12-08-gha-missing-third-party-deps.md` and
`updates/2026-12-08-gha-newly-extracted-deps.md` — I should have read those before reporting 38. **The
corpus instruction is literally "do not re-report; document as fixed."**

## Why the flags were stale: the review layer is mostly historical
Measured across all 420 workflows that have both a review and a `meta.json`:

| | |
|---|---|
| review cites the run `INDEX.json` currently lists | **150** |
| **review cites an OLDER, superseded run** | **267 (64%)** |
| review cites no run id | 16 |

A review is evidence about *the run it read*. 267 of them describe a state that has since been replaced —
which is exactly how a flag set can be simultaneously "evidence-grade" and out of date.

## The three live defects, and what I did
1. **`validation-gates`** — run `48171012387` (success, 152 s) logs
   `fredapi failed for DTWEXBGS: No module named 'fredapi'` and the same for `pandas_datareader`.
   Neither is installed; the dollar-index input degrades silently.
   **Fixed `118d0993`** — added `fredapi pandas-datareader` to its pip install, with the reason in-line.
2. **`fx-cost-overlap`** — run `48100804769` (success, 396 s) logs
   `CHAIN_FAILED - ModuleNotFoundError("No module named 'tools.fx_meanrev_research'")`. The workflow sets
   **no** `PYTHONPATH`, so `tools.*` cannot resolve from the workspace root.
   **Fixed `4cb704ab`** — job-level `PYTHONPATH: ${{ github.workspace }}`.
   Validated: `workflow-pythonpath-guard` **completed / success** on that commit.
3. **`backtest-and-deploy`** — `[v11.6] transaction_costs not available (using defaults)` at
   **2026-12-08T14:59:20Z**, i.e. *after* the peer's fix window. `alpha_engine/transaction_costs.py`
   exists; the caller imports bare `transaction_costs`. **Not fixed** — that is a code import path, and
   the consequence matters: the cost model falls back to **defaults**, so anything labelled "after cost"
   in that path is not using the real model.

## Guard added: review staleness is now visible
`validate_corpus.py` prints, on every run:

```
INFO: 150 reviews examined the run INDEX.json currently lists, 267 examined an OLDER run (superseded),
16 cite no run id. A review is evidence about the run it read; a stale one cannot support a verdict
about current behaviour, which is how already-fixed defects get re-reported.
```

Non-fatal: re-reviewing 267 workflows is a work item, not a lint failure.

## What this changes
- Wakeup 46's "38 HIGH silent failures published as green" is **1 live workflow defect, 1 live import
  defect, 1 code-level defect, and 35 stale flags.** The number was right about the reviews and wrong
  about the workflows.
- The process fix is worth more than the three repairs: **check a flag against the current file before
  reporting it, and check the review's run id against the workflow's latest run before believing it.**
