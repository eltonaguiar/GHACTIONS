# mysql-trading-sync: the module imports pandas, the job installed only pymysql — 2026-12-09 (wakeup 81)

`module_not_found:17` was one of the sweep's FAIL rows and the triage group flagged it as "module `alpha_engine`,
not declared". That diagnosis does not survive reading the code.

## Why the obvious answer is wrong
The job runs:

```yaml
run: python -m pip install pymysql      # this was the entire dependency install
...
if python -m alpha_engine.mysql_trading_sync; then
```

`python -m <pkg>.<mod>` from the repo root puts the working directory on `sys.path`, so `alpha_engine` **is**
importable — the parent package was never the problem.

## What it actually is
`alpha_engine/mysql_trading_sync.py` imports at module level:

```python
from alpha_engine import config as _ae_config            # config.py: json, os, pathlib only - fine
from alpha_engine.outcome_resolver import compute_pnl    # <- this one
```

and `alpha_engine/outcome_resolver.py` (173,497 B) carries:

```python
import pandas as pd
```

The job installs `pymysql` and nothing else, so the process dies inside the second import, before it ever
opens a MySQL connection. Seventeen occurrences, all the same line.

## Fix — `fc2beaed360b`
```yaml
run: python -m pip install pymysql pandas
```
`pandas` brings `numpy` as its own dependency. The cron is hourly (`54 * * * *`), so **the next run at :54
validates this without a dispatch** — that is the run id to cite.

## What I did not do
The triage group also flagged `ab_analysis`: its `Run A/B Analysis` step carries `continue-on-error: true`, so a
traceback there can never fail the job — which is exactly why the corpus kept a green badge on a workflow whose
log holds a bare `Traceback (most recent call last):`. Removing `continue-on-error` would turn a currently-green
workflow red, and whether the A/B import failure is expected (A/B disabled by design) or a real defect is a
decision for whoever owns `ml_gatekeeper.ab_analysis`. Left in place and recorded.

## Method note
The subagent's confidence was "Very High" on a wrong module name. The two things that settled it were cheap and
local: read the workflow's pip line, then read the module's top-level imports. Both are `raw.githubusercontent.com`
fetches — no API calls at all.
