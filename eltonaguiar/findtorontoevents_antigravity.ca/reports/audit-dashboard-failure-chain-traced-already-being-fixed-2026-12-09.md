# The audit-dashboard failure chain, traced to one line — and it was already being fixed — 2026-12-09 (wakeup 54)

The most expensive workflow in the repo (80.7 min median, 65 % non-success) fails in a way worth naming
exactly, because the failure text points at the wrong step.

## The chain
Run **`48220442829`** (head `705bbb80`, 2026-12-09T03:22Z) reported two failed steps:
`Generate dashboard payload and build HTML` and `Verify deploy freshness`. The second is a consequence:

```
AttributeError: 'list' object has no attribute 'get'
   audit_trail/dashboard_generator.py, in generate()
   if gm_stocks and gm_stocks.get("consensus_picks"):
```

`gm_stocks` is read from `data/goldmine/stock_picks.json`, which can be a **list** as well as a dict. When it
is a list, `generate()` dies, the payload is never written, and forty minutes later the freshness step fails
with:

```
##[error]published payload generated_at 2026-12-09T01:25:03+00:00 is 3.4h old > 3.0h threshold
##[error]could not read the payload: HTTP 404 from .../audit/data/dashboard_data.json
```

So **one optional source aborted the whole payload**, and the red badge lands on the deploy step rather than
on the line that broke. Reading only the failing step's name would send an investigator to the FTP path.

## It is already fixed, and the fix is being validated right now
Current main guards the shape at `dashboard_generator.py:9573`:

```python
if isinstance(gm_stocks, list):
    ...
    gm_stocks = {}
```

Landed in **`e8419d1b`, 2026-12-09T05:27:21Z** — *"fix(audit): one optional source must not abort the whole
/audit payload"* — two hours after the failed run. Its validation run is **`48236155786`** (same head,
dispatched 05:27:32), which is **in progress at 85 minutes** as this is written. That run, not mine, is the
one that will say whether the fix holds.

## Run history around it
| created (UTC) | head | result |
|---|---|---|
| 2026-12-08 12:50 / 12:51 / 12:53 | three commits | failure, failure, failure (a manual retry storm) |
| 2026-12-08 15:16 | `7a0c5e20` | failure |
| 2026-12-09 00:36 | `9107cf30` | success |
| 2026-12-09 03:22 | `705bbb80` | **failure** — the chain above |
| 2026-12-09 05:27 | `e8419d1b` | in progress (the fix's validation) |

## The rule I keep failing, now with a sixth instance
Every incident I have mis-reported this loop has the same shape: a log is older than the file. This one is my
sixth. The check that prevents it is one call —
`/commits?path=<file>&per_page=1` — and comparing that timestamp to the run's. Had I done it first, I would
have opened with "this failed at 03:22 and was fixed at 05:27, validation in flight" instead of "root cause
found".

The genuinely useful residue is not the bug, it is the shape of the report: **a red step's name is not where
the defect is.** `Verify deploy freshness` was red; the cause was 40 minutes and one exception earlier.
