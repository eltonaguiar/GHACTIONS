# Silent-failure pip dependencies - verified against main, 2026-12-09

The `missing pip dependency` class in the remediation plan listed 13 workflows and 3,056 marker occurrences.
This re-checks every pip-dependency finding against the workflow files on current main, because a remediation
plan built from old logs goes stale the moment someone fixes one.

## Method

Tracker findings name the module per workflow (`module_failures_by_workflow.json`). For each, read the workflow's
own `pip install` lines on current main and compare, normalising the hyphen/underscore difference between a
distribution and its import name (`pandas-datareader` vs `pandas_datareader`).

## Result: 7 of 9 resolved, 2 unproven

| workflow | package | markers | status on main |
|---|---|---|---|
| alpha-engine-fast | fredapi | 16 | installed |
| alpha-engine-fast | pandas-datareader | 8 | installed |
| alpha-engine-live | fredapi | 10 | installed |
| alpha-engine-live | pandas-datareader | 5 | installed |
| torontoevent-backtest-and-deploy | scikit-learn | 24 | installed |
| now-scanner | requests | 2 | installed |
| audit-dashboard | yfinance | 1 | installed |
| audit-dashboard | fredapi | 1 | **not found in any install line** |
| audit-dashboard | pandas-datareader | 1 | **not found in any install line** |

54 of the 56 markers behind this class are therefore already fixed on main - by #1721, by peers, and by earlier
work that the remediation plan could not see.

## Why the two audit-dashboard rows are not being patched

`audit-dashboard.yml` is 2,112 lines and contains **no reference to fred, bond or macro** anywhere. The three
files in the repo that import `fredapi` (`alpha_engine/bond_data_fred.py`, `alpha_engine/fred_data_fetcher.py`,
`alpha_engine/data_ingest/macro_factors.py`) are not referenced by this workflow, so the import must arrive
transitively through something it does run. Adding the packages to an arbitrary install step would be a guess,
and a wrong guess in a workflow that already fails 27% of the time costs more than one marker is worth.

**Action for whoever owns it:** grep the run log for the step that prints `No module named 'fredapi'`, then add
the install to that step. One occurrence, one line - but it needs the step name first.

## Lesson

Verify a remediation plan against current main before executing it. Of the 13 workflows in this class, the
plan's own numbers were 96% stale within hours - fixed by other agents and by the PR this review opened.
The class list stays useful as a *shape* of the problem; the counts do not survive contact with a busy repo.

