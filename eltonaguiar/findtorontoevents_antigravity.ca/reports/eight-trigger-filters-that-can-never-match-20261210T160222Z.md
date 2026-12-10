# Eight trigger filters that can never match, and one guard that was switched off by its own filter

**Measured 2026-12-10T16:02:22Z** against `origin/main@20bbab5f` (53,747 files), not a local working tree.

## What was checked

Every positive entry in every `paths:` / `paths-ignore:` list in every `on:` trigger across **447 stored workflows** —
**267 push globs plus the pull_request legs** — matched against a freshly fetched `origin/main`.

Two implementation details decide whether this measurement is worth anything:

- **`fnmatch` has no `**` semantics.** `audit_trail/**/*.py` there requires a literal `**` path segment and matches
  nothing. My first pass used `fnmatch` and produced **11 false positives**.
- **A negation is not a path.** `!docs/**` is an exclude; counting it as an unmatched glob produced more noise.
- **A working tree is not `main`.** My first run used the stale local clone and reported 6 dead filters; **4 were clone
  lag** — `tools/check_fix_survivals.py` and `fixes/survival_manifest.json` exist on main and the contents API proved it.
  This is the **third** time clone staleness has nearly produced a false defect report here.

## The finding

**8 distinct filter rows across 7 workflows name a path that no file on `main` matches.**

| workflow | dead filter | why it can never match |
|---|---|---|
| `strategy-performance-no-regression` | `alpha_engine/data/strategy_performance.json` | **gitignored (.gitignore:684)**, 404 on main — the file's own header already says "CANNOT FIRE, EVER" |
| `asset-class-freshness-watchdog` | `audit_dashboard/data/dashboard_data.json` | **gitignored (.gitignore:222)**, 404 on main |
| `quant-auditor-fast-pr` | `audit_dashboard/data/dashboard_data.json` | same gitignored artifact |
| `quant-auditor-fast-pr` | `.claude/agents/quant-performance-auditor-fast.md` | 404 — moved or renamed |
| `hypothesis-registry-guard` | `tools/hypothesis_registry*.py` | harnesses live in `tools/hypothesis/h0*.py` (25 files) + `tools/hypothesis_test_harness.py` |
| `battle_test` | `.github/workflows/battle_test.yml` | live state is **deleted**; the file is `battle_test.yml.retired` |
| `ci-tests` | `conftest.py` | no root conftest exists (only `tests/conftest.py`, already covered by `tests/**`) |
| `torontoevent-backtest-and-deploy-roocode` | `.github/workflows/torontoevent-backtest-and-deploy-ROOCODE.yml` | exists only as `disabled/…-ROOCODE.yml.disabled` |

## The one that mattered enough to fix

`hypothesis-registry-guard` exists to protect an **append-only registry** when the tooling around it changes. One of its
two trigger globs — `tools/hypothesis_registry*.py` — matched nothing, so **editing any of the 25 hypothesis harnesses did
not run the guard**. Its `pull_request` leg was also missing the self-reference its `push` leg had.

**PR #2080** replaces the dead glob in both triggers with `tools/hypothesis/**` + `tools/hypothesis_test_harness.py`, and
adds the self-reference to the PR leg. Every positive glob in both blocks now matches ≥1 file on `origin/main`.

The other seven are **documented, not fixed**: three of them need a decision (un-ignore a generated artifact, or change the
trigger to `workflow_run`/`schedule`), and two are retired or deleted workflows whose filters are moot.

## The gate that stops this recurring

`tools/check_push_path_filters.py`:

- reads the stored `latest/workflow.yml` per slug, extracts positive entries from `paths:` **and** `paths-ignore:` under
  every trigger;
- matches with correct `**` semantics (`**/` → `(?:.*/)?`, `**` → `.*`);
- **requires `--repo-root` and a `--tree-ref`** — it will not read a working tree, because that is how I got 4 false
  positives;
- returns **UNKNOWN (exit 2)** on an empty file list instead of a vacuous pass;
- **fails on any finding that is not allowlisted**, regardless of count — the allowlist is residue with a named fix, not a
  budget;
- `--self-test`: **8/8**, including "negation is skipped, not flagged", "`**/` matches zero directories", and "an empty file
  list flags positives, not negations".

Measured now: `0 unallowlisted dead filters; 8 known residue rows carry a named fix`, ceiling 8 (may shrink, not grow).

## Rule

**A path filter naming a gitignored file can never fire.** Before believing a trigger exists, check `.gitignore` and ask the
contents API — a push diff can only contain tracked files, and a working tree can be older than `main`.
