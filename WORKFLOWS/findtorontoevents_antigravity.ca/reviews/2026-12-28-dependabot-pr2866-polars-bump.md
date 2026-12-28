**VERDICT: APPROVE (merge) - LOW risk, with one environment caveat**

PR #2866 `deps(pip): bump polars from 0.20.0 to 2.2.0` (dependabot, head 3a3f6608, MERGEABLE).
Diff is one line: `trading_system/requirements.txt` `polars==0.20.0` -> `polars==2.2.0`. No code change.

**Why the green badge alone was not accepted**
At review time the only checks on the PR were `guard` SUCCESS, `Gitleaks PR diff scan` SUCCESS and
`Gitleaks tree + recent commits scan` SKIPPED: dependabot PRs get no test run here, so CI says nothing
about whether polars 2.2.0 is compatible with this repo.

**Independent measurement (main @ FETCH_HEAD, fetched 2026-12-28)**
- `git grep -n -E 'import polars|from polars' FETCH_HEAD -- '*.py'` -> no matches (exit 1). Nothing in
  the repository imports polars.
- `git grep -n -i polars FETCH_HEAD -- trading_system` -> only `trading_system/requirements.txt:16`.
- No file under `.github/workflows` references `trading_system/requirements.txt`
  (`git grep -n 'trading_system/requirements' FETCH_HEAD` hits only docs/memory/updates;
  `updates/2026-12-12-security-dependency-bumps.md` already recorded the same fact).
- PyPI metadata for polars 2.2.0: `requires_python >=3.11`, depends on `polars-runtime-32==2.2.0`.

**Caveat (not a blocker)**
polars 2.2.0 needs Python >= 3.11 while one workflow still declares `python-version: "3.10"`; that
workflow does not install this requirements file, so nothing in CI breaks. A local dev venv on 3.10
would fail to install the pin.

**Decision basis:** the pin is unused by code and by CI, so the bump changes no runtime behaviour and
keeps the manifest from drifting two majors behind. Merge is the owner's call; no merge performed by
this seat.

## Runtime addendum (measured in a clean venv, Python 3.14.9, 2026-12-28)

The verdict above rested on static evidence only; this section adds execution.

- `python -m venv` (Python 3.14.9) + `pip install polars==2.2.0 numpy` -> rc 0; `polars 2.2.0`, `numpy 2.5.5`.
- Functional smoke on 2.2.0 (all rc 0): eager group_by/agg/sort, join how="left", with_columns + filter,
  rolling_mean, lazy().group_by().agg().collect(), str.to_datetime(time_zone="UTC") -> Datetime(us, UTC).
- With the sibling pins `pandas==3.1.2` + `numpy` installed: `DataFrame.to_pandas()` / `from_pandas()` /
  `to_numpy()` all work, **but `to_pandas()` now requires pyarrow** (ModuleNotFoundError without it;
  polars 0.x's numpy path is gone). With pyarrow 27.0.0 present, round-trip works (shape preserved).
- The pinned `pyarrow==14.0.1` does NOT build on Python 3.14: `pip install --dry-run` of the
  data-processing block fails at pyarrow in BOTH the old (`polars==0.20.0`) and new (`polars==2.2.0`)
  variants - identical outcome, so this is pre-existing and not caused by this PR.
- Whole-file `pip install --dry-run -r trading_system/requirements.txt` is blocked on Windows by
  `uvloop==0.19.0` ("uvloop does not support Windows at the moment") - also pre-existing, unrelated.
- `polars==0.20.0` itself still installs on 3.14 (cp38-abi3 wheel), so the bump is not required for 3.14
  support, but it is a supported, working upgrade.

**Pin drift this PR leaves behind:** `KIMI_CLAW_RESEARCH_FEB162026/trading_system/requirements.txt`
(byte-identical sibling, also `polars==0.20.0`) and `LIVE_TRADING_SYSTEM_ARCHITECTURE.md:341`
(`polars==0.20.0  # For faster DataFrame operations`) still pin the old version after merge. Whoever
merges should bump those in the same pass.
