# The rollback switch that needed a restart — and why the test suite can't parallelise — 2026-12-09 (wakeup 89)

## How this was found
Chasing the 7 xdist failures from `48263116277` (`assert 'commodity-inverse-kill' == 'retired-composite'`).
`alpha_engine/strategy_blocklist.py` has **no file I/O at all** — only `frozenset` constants and `os.environ`
reads inside functions — so the leak could not be filesystem state. It is import-time freezing in a dependency:

```
alpha_engine/commodity_kill_switch.py:44
_COMMODITY_INVERSE_KILL_DISABLED = os.getenv("COMMODITY_INVERSE_KILL_DISABLED", "0") == "1"
```

consumed at `:259` and `:340` as `if _COMMODITY_INVERSE_KILL_DISABLED:`.

## Two consequences, both real
**1. The documented rollback did not roll back.** The module's own docstring says:

> `- Set env COMMODITY_INVERSE_KILL_DISABLED=1 to bypass all rules`

A process that imported this module at start-up — a scanner that has been running for hours — keeps the frozen
`False` and ignores the export. The switch only takes effect after a restart, which is precisely what you cannot
do comfortably in the middle of an incident. The same file already reads `M055_KILL_GATE_ENABLED` at call time
(`:316`), so the two switches behaved differently for no stated reason.

**2. It is why the suite cannot be parallelised.** `tests/test_strategy_blocklist_rapid_fire_vsb.py` has a
correct-looking autouse fixture:

```python
@pytest.fixture(autouse=True)
def _restore_module(monkeypatch):
    monkeypatch.delenv("RAPID_FIRE_VSB_KILL_DISABLED", raising=False)
    importlib.reload(blocklist)
```

`importlib.reload(strategy_blocklist)` re-executes that module, but **cannot re-read a constant another module
already froze**. So the kill-switch state depends on when `commodity_kill_switch` was first imported — i.e. on file
order within the worker. Serially that order is fixed and the tests pass; under xdist the distribution changes and
7 fail. The fixture gave a false sense of isolation.

## Fix landed
`c3f99551538a` — the constant becomes a call-time read:

```python
def _commodity_inverse_kill_disabled() -> bool:
    return (os.environ.get("COMMODITY_INVERSE_KILL_DISABLED") or "").strip() == "1"
```

with both call sites rewritten, a docstring recording why, and `compile()` verified before the push. Behaviour is
unchanged for a steady environment; the difference is that an export now takes effect on the next call instead of
the next restart. Only two references existed, both file-local (`gh search code`), so nothing else consumed the
constant.

## What this means for parallelising ci-tests
This was **one** of the reasons xdist failed. The other six failures were not captured in detail. So: do not
re-attempt xdist until the remaining failures are identified with the same method — a shared *call-time* env read
is fixable, but a test that sets `os.environ[...]` directly without `monkeypatch` is a different repair. The serial
configuration stays.

The general rule this adds to the audit's list: **read rollback/feature flags at call time, never at import.** An
import-time flag is a flag that cannot be flipped in the process it governs.
