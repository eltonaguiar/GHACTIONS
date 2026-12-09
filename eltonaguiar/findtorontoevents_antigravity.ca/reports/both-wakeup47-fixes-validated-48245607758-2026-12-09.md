# Both wakeup-47 fixes now carry a validation run — 2026-12-09 (wakeup 49)

## Fix 1 — `validation-gates`: fredapi + pandas-datareader
**Run `48245607758`** (workflow_dispatch on current `main`, head `c7a1f97f`, which contains
`118d0993`): **completed / success**.

The log shows the install and the resolved versions:

```
Run pip install pymysql arch numpy pandas pytest pyyaml fredapi pandas-datareader
Collecting fredapi
Using cached fredapi-0.5.2-py3-none-any.whl.metadata
Using cached pandas_datareader-0.11.1-py3-none-any.whl.metadata
Successfully installed … fredapi-0.5.2 … pandas_datareader-0.11.1 …
```

and a scan of **every** log file in the run finds **no `No module named 'fredapi'` and no
`No module named 'pandas_datareader'`** — the failure signature that the review mined from run
`48171012387` is gone from the run's own output.

**What that does and does not prove.** It proves the packages install and the run passes without the
import error. It does **not** prove DTWEXBGS now loads: no `DTWEXBGS` line appears in the log at all, so
the fetch path may not have executed in this run — and `fredapi` needs a FRED API key, so the next real
execution might surface a different error rather than success. The honest verdict is
**import failure gone; data path unconfirmed.**

## Fix 2 — `fx-cost-overlap`: job-level PYTHONPATH
`workflow-pythonpath-guard` **completed / success** on the commit that added it (`4cb704ab`). No dedicated
run has exercised the strategy chain yet (the workflow is dispatch/schedule-triggered and I did not
dispatch it), so this one is validated by its guard, not by its own log.

## Lint status for both
| workflow | lint verdict |
|---|---|
| `fx-cost-overlap` | push run `48244433291` → **success** |
| `validation-gates` | push run `48244429251` → **cancelled** (workflow-lint's `cancel-in-progress` superseded it), then dispatched run `48245262179` → **success** |

The cancellation is worth noting on its own: `workflow-lint` does not cancel *runs of itself*, it cancels
the *pending* one when a newer push lands, so a workflow edit made immediately before another agent's push
never gets linted unless someone re-dispatches. That is how a YAML change can land with no lint verdict and
nobody notice.

## Still open from the triage
`backtest-and-deploy` logs `transaction_costs not available (using defaults)` as recently as
`2026-12-08T14:59:20Z`. `alpha_engine/transaction_costs.py` exists; the caller imports it as a bare module.
Not fixed — it is a code import path, and while it stands the cost model on that path uses **defaults**.
