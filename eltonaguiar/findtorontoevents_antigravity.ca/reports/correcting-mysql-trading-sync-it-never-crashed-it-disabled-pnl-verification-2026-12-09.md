# Correcting my own mysql-trading-sync diagnosis: it never crashed — it silently disabled PnL verification — 2026-12-09 (wakeup 83)

## What I published two cycles ago
> "Every run died inside that second import, before it ever opens a MySQL connection. Seventeen occurrences, all the
> same line." — `reports/mysql-trading-sync-needed-pandas-not-alpha_engine-2026-12-09.md`

**That is wrong**, and the workflow's own history says so: `mysql-trading-sync` ran at 04:58, 05:58, 07:01 and
07:58 today, **all `completed / success`**. A workflow cannot have been dying on every run.

## What the code actually does
`alpha_engine/mysql_trading_sync.py` L36-44:

```python
try:
    from alpha_engine.outcome_resolver import compute_pnl as _compute_pnl
except ImportError:
    try:
        from outcome_resolver import compute_pnl as _compute_pnl  # type: ignore
    except ImportError:
        _compute_pnl = None  # verification disabled if module not importable
```

The import is **guarded**, and the guard has a name: `_compute_pnl = None`. With `pandas` absent (the job installed
only `pymysql`), `outcome_resolver` raises `ImportError`, both fallbacks fail, and the script continues with
**PnL verification switched off** — while the run stays green.

## Why that is worse than a crash
The file's own comment (L26-35) explains what `_compute_pnl` exists for: recomputing `pnl_pct` from
`entry_price`/`exit_price`/`direction` and rejecting rows that disagree, because the previous blind-trust writer
produced the **`trading_picks` vs `at_signal_outcomes` divergence** documented in
`reports/peer_claude-exit-logic-divergence_2026-05-31.md`. For as long as `pandas` was missing, that integrity
check was off, on every hourly run, with a green badge.

## Where the 17 log hits actually came from
The workflow's own comment at L53-56 records an earlier fix: the step used to invoke the script **by path**, so
`from alpha_engine import config` failed at top level — *"Failed all 3 retries every run (~66x)"* — and that would
have exited 1 (red). It now uses `python -m`, which puts the repo root on `sys.path`. The sweep's
`module_not_found:17` is from that era, not from the guarded `pandas` import, which raises nothing visible.

## So what is `fc2beaed360b` worth?
Still correct and still worth landing: with `pandas` installed, `_compute_pnl` is no longer `None` and the PnL
verification actually runs. But it is **not** a crash fix — it re-enables a check that was silently off. The
distinction matters because it changes what the validating run must show: not "the job stopped failing" (it never
failed) but "verification is no longer disabled", which is **not visible in the run conclusion at all**.

That is the fourth instance today of the same shape:
| workflow | green because | check that was off |
|---|---|---|
| `audit-dashboard` | `\|\| true` on installs | `yfinance` DXY gate, `ml_gatekeeper` A/B |
| `strategy-exploration` | verdict never read `hub_canonical` | the board being published (19 h) |
| `fx-cost-overlap` | `except Exception` around the chain | FX mean-reversion chain (`CHAIN_FAILED`) |
| `mysql-trading-sync` | `except ImportError` | `pnl_pct` verification (`_compute_pnl = None`) |

## The generalisable rule
A guarded import with a `= None` fallback needs a **positive assertion** that the guard did not fire — a printed
line, a payload field, or a step that fails when verification is off. Otherwise the check's absence is
indistinguishable from its passing, which is exactly what this audit keeps finding.

For this workflow the cheap version: after the sync, fail the step if `_compute_pnl is None`.
