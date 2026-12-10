# 2026-12-10T10:40Z — `db_health.json` is not self-contradictory; my note was

## The correction first

A carried note said this artifact contradicted itself: *per-check `ok: true` vs `overall.checks_failed: 2`*. It does not.
`tools/db_health_check.py` computes the verdict from `data.threshold_pass` and `data.tier`; `ok` only means *the check
ran*. The live payload (`generated_at 2026-12-10T09:09:10Z`, 523 s) is internally consistent:

| check | `ok` | `data.threshold_pass` | `data.tier` | detail |
|---|---|---|---|---|
| `pnl_integrity` | true | true | green | |
| `ghost_rows` | true | **false** | **red** | **24,066 rows across 11 cohorts** |
| `open_bloat` | true | **false** | **red** | open_count **26,570** |
| `won_pnl_contradiction` | true | true | green | |
| `status_standardization` | true | true | green | |

`reports/audit-integrity-failure-attributed-2026-12-10T0250Z.md` said so already, in these words: *"`ok` means the check
ran, and the verdict is `data.tier`. That is a naming trap worth stating plainly: anyone filtering on `ok` would conclude
five clean checks and no banner."* The corpus was right; the stale claim was mine.

## But the trap is worth removing

A field named `ok` that is `true` on a red check caught its own reviewer. #1981 adds the fields a consumer should read and
derives `overall` from them, so "passed" has one definition:

```python
check["passed"]  = bool(check.get("ok") and data.get("threshold_pass", True))
check["verdict"] = data.get("tier") or ("error" if not check.get("ok") else "unknown")
```

Verified by extracting the patched `_annotate_check` and running it against the live `checks` block: `checks_passed=3,
checks_failed=2, any_red=True` - identical to the live `overall`. An errored check annotates as `passed=False,
verdict=error` and is still counted.

## What the two red checks actually are

- **`ghost_rows`: 24,066 rows in 11 cohorts** - 14.8% of `trading_picks` (162,725) as attributed in the 02:50Z report,
  concentrated in two producers rather than spread across the fleet.
- **`open_bloat`: 26,570 open rows** with `hours_since_last_close: 0` and `validator_frozen: false` - so the resolver is
  running, and the backlog is not a frozen writer.

Both are data conditions, not harness failures: `harness_healthy: false` follows from `checks_failed == 2`, and
`banner_should_show: true` is the correct output.
