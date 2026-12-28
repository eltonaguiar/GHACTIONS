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
