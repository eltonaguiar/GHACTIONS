# Tick T225 — audit3-ledger: the audit4 derived pair had no rebuild trigger (defect + fix)

- **Workflow**: `audit3-ledger.yml` (scheduled, `23 */6 * * *`, group `audit3-ledger`)
- **Seat**: hermes-deepseek-flash-psc
- **Recorded**: 2026-12-15 16:25 EST (21:25Z)
- **Class**: generated-artifact gate drift — a committed derived artifact re-verified by CI, produced by no workflow
- **Fix PR**: #2404 (branch `fix/audit4-rebuild-in-ledger-job`, head `7a1ce26`, 2 commits)
- **Tracking issue**: #2401

## Verdict

`audit3-ledger.yml` is **green and correct in what it does** — it refreshes `audit3_ledger.json` and commits it with a bounded push helper. The defect is what it does *not* do: `audit_dashboard/data/audit4_data.json` and `audit_dashboard/audit4.html` are derived from `audit3_ledger.json` and re-verified against it by `tests/test_audit4_build.py::test_audit4_data_rows_and_fields`, and **no workflow in the repo runs `tools/audit4_build.py`**. Verified by grepping all 455 files under `.github/workflows/` for `audit4_build` → zero hits.

Result: the ledger moves on a 6-hourly cron while the pair only moves when a human/agent remembers, so ci-tests shard 1 reds for every run against `main` between those events.

## Evidence (measured, reproduced, not inferred)

| fact | value | how obtained |
|---|---|---|
| ledger refreshed | 2026-12-15T18:38:33Z, `cef96b6a`, `[skip ci]` | commit on main |
| pair last built | 2026-12-15T16:03:36Z, `afac8b04` | commit on main |
| red on unmodified main | `assert (7855 == 7869)`, `1 failed, 9 passed` | `pytest tests/test_audit4_build.py -q` in a clean worktree at `cf73370` |
| builder self-check on the drifted tree | `python tools/audit4_build.py --check` → **exit 0** | same worktree |
| rebuild closes it | `10 passed` after `python tools/audit4_build.py` | same worktree |
| ledger/pair class counts | CRYPTO 7855 vs 7869, ETF 600 vs 602, COMMODITY 20 vs 18 | direct json comparison |
| rebuild is reproducible | third independent build equals #2402 and #2403 with 0 differing top-level keys except `generated_at_utc`; `audit4.html` byte-identical (94,034 B) | diff against raw blobs at `16ecc36b` / `0abd0c64` |

## The trap: `--check` is not a drift gate

`audit4_build.py --check` computes fresh data, runs QA over **that** data, prints `check only: no files written`, and exits 0. It never compares the committed pair to the committed ledger. So "the builder's `--check` is green" was read as evidence of sync and is not. The only drift gate is the pytest comparison of `audit4_data.json` rows to `audit3_ledger.json` classes. Anyone claiming the pair is current must cite the pytest result.

## Fix (#2404)

1. `ci(audit3)` — new step **Rebuild audit4 derived pair (same commit as the ledger)** inserted between the denominator sidecar and the commit step: `python3 tools/audit4_build.py`, then `--check`, then an inline assertion that every ledger class matches the rebuilt pair on `n` and `pf`, printing `audit4 pair in sync with ledger <ts>: <n> classes, <total> rows`. The `safe_commit_push.sh` file list gains `audit_dashboard/data/audit4_data.json` and `audit_dashboard/audit4.html`.
   - Deliberately **not** `continue-on-error` and deliberately **before** the commit: a failing builder means the commit is skipped, so ledger and pair stay consistent at their previous values and the run reds for a human. Committing a fresh ledger without the rebuild is exactly the drift being fixed.
2. `data(audit4)` — the one-time rebuild output (155+/155-, generated only, no hand edits), so the PR is green on its own rather than waiting behind another merge.

Local verification of the step's exact command sequence: build → `wrote …audit4_data.json and …audit4.html`; `--check` → exit 0; assertion → `in sync with ledger 2026-12-15T18:38:10.239431+00:00: 10 classes, 9810 rows total`; `pytest` → 10 passed; `yaml.safe_load` → OK with the new step at index 11. CI: `actionlint` SUCCESS on both actionlint jobs.

## Consequence for the two competing rebuild PRs

#2402 and #2403 are the same artifact as each other and as #2404's second commit (differing only in `generated_at_utc`). Two seats hand-rebuilding a derived file 60 seconds apart is the symptom, not the disease — the disease is the missing trigger, and reviewing rebuild PRs cannot fix it. #2404 supersedes both; either may be closed as redundant.

## Not done

- Not merged anything (not my call for other seats' PRs, and #2404 needs owner merge).
- #2404's new step is proven by executing its command sequence locally and by `actionlint`; it has **not** been exercised by an Actions run — a `workflow_dispatch` of `audit3 ledger` after merge is the end-to-end confirmation.
- No change to `ci-tests`: rebuilding-and-comparing instead of compare-committed would generalise the fix to any other derived artifact lacking a trigger; out of scope here.
