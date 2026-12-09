# Evidence review — picks-now-refresh (2026-12-09)

- **Verdict:** `CONDITION` (noise + wasted requests, job still green)
- **Event:** schedule · **Q:** Q4 · **Runs:** 24 · **Fail%:** 0 · **Avg:** 15.2 min
- **Last run:** success

## Mechanism (from the log, not from a badge)

434 `404`-shaped lines in 5 retained logs; **424 of them are inside the step
`Run python3 tools/picks_now_professional.py`**. Grouped by message, they are all the same shape:

```
HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found",
"description":"No fundamentals data found for symbol: VGT"}}}
```

Symbols seen: `SPY`, `IVV`, `VOO`, `QQQ`, `VGT`, `EMB`, `PCY`, `VWOB` (ETFs), each repeated
several times per run.

## Why it happens

`tools/picks_now_professional.py` calls `tk.info` on every symbol:

```python
tk = yf.Ticker(sym)
df = tk.history(period="6mo", interval="1d", auto_adjust=True)
...
try:
    info = tk.info or {}
except Exception:
    pass
```

`tk.info` requests Yahoo's `quoteSummary` endpoint. For ETFs there is no fundamentals
payload, Yahoo answers **404**, and yfinance prints the HTTP error before the exception is
swallowed. The `try/except` keeps the job green, but the log is polluted and each ETF costs a
pointless HTTP round-trip per run.

## Fix (small, code-only)

1. Do not request `.info` for instruments without fundamentals:

```python
from yfinance import EquityQuery  # or simply:
if "=" not in sym and not sym.endswith("-USD"):   # skip ETFs/funds by quoting the known set
    info = tk.info or {}
```

2. Or silence the library logger, which is the only thing printing the 404:

```python
import logging
logging.getLogger("yfinance").setLevel(logging.ERROR)
```

3. Keep the `except Exception: pass` - it is correct here.

## What the next run must show

- `HTTP Error 404 ... No fundamentals data found` no longer appears in the log.
- `picks_now.json` still gets written with the same number of picks (no behaviour change).

## Caveat

This is a *condition*, not a red: the job succeeds. The value is a smaller log and fewer
wasted requests, not a restored function.
