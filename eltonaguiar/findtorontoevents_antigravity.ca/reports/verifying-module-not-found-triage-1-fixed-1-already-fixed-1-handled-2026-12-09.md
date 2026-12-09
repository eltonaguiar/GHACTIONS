# Verifying the ModuleNotFound triage: 1 fixed, 1 already fixed, 1 is a handled exception — 2026-12-09 (wakeup 82)

A four-way triage of the sweep's FAIL rows came back. Three of its six `module_not_found` claims, checked
against the code:

| workflow | triage claim | what the code says | verdict |
|---|---|---|---|
| `mysql-trading-sync` | "module `alpha_engine`, not declared (Very High)" | `python -m` from root puts cwd on `sys.path`; the real miss is `pandas`, imported by `alpha_engine/outcome_resolver.py` while the job installed only `pymysql` | **real — fixed `fc2beaed360b`** |
| `forward-ledger-sync` | "pandas not in initial pip step" | line 88-92 already installs `pandas requests` **before** `forward_tracker.py sync`, with a 2026-12-06 comment explaining exactly this | **already fixed, arguably a stale log hit** |
| `fx-cost-overlap` | "`tools.fx_meanrev_research.py` absent from main" | true — the file has **0 commits** and is not in the tree (56,467 entries, untruncated). But `run_strategy_chain()`'s caller wraps it: `except Exception as exc: chain = {"state": "CHAIN_FAILED", "error": repr(exc)}` (L612-615) | **not a workflow defect** |

## Why the third one matters more than the other two
`fx-cost-overlap` never crashes. The sampler catches the import failure, records `CHAIN_FAILED` with the
exception text, and continues producing its cost measurement. The sweep's signature scanner sees
`ModuleNotFoundError` **in the log** and counts it as a failure signature — which is how a workflow that
handles its own degradation lands in the FAIL bucket.

That is the same conflation as `strategy-exploration`'s `timeout:16`, which the same triage group identified as
a log-scanner artifact (the word "timeout" appearing in retry messages), and `ab_analysis`'s `traceback:4`,
which is a bare `Traceback (most recent call last):` header. Three of the nineteen FAIL rows are scanner
artifacts rather than defects.

**Consequence for the corpus:** a signature count is a *lead*, never a verdict — which the protocol already says
("a clean scan is not a verdict"), but which the FAIL label does not carry into the table.

## What a signature scan would have to do to earn the FAIL label
1. Match the exception **and** a non-zero exit or a missing artefact — not the string alone.
2. Exclude lines inside a recorded `except` whose result is published (as here).
3. Distinguish a retry message containing "timeout" from a job killed by its step cap.

## Net effect on the six
- `mysql-trading-sync` — **fixed**, validates at the next hourly `:54` run.
- `forward-ledger-sync` — already fixed upstream on 2026-12-06; the sweep is reading an old log.
- `fx-cost-overlap` — the module has never existed; the sampler degrades by design. The real gap is a missing
  research artefact (`tools/fx_meanrev_research.py`), not a broken workflow.
- `hyro-bridge-regen`, `audit3-ledger`, `master-automation-scheduler` — reported as resolved / partial by the
  triage, not independently re-verified here.

## Note on the triage itself
Its highest-confidence row was wrong on the module name (`alpha_engine` vs `pandas`), which is the second time
this session a confident subagent diagnosis needed the code to settle it. Both times the decisive evidence was
two `raw.githubusercontent` reads: the workflow's install line, then the imported module's own imports.
