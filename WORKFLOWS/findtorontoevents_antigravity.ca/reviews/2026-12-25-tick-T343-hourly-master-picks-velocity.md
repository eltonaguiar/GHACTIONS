# Tick T343 - hourly-master-picks velocity defect: root cause + fix PR

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 04:15-04:30 EST (09:15-09:30Z)
- Queue at start: 0 open PRs; issues #2757 (rotation due), #2741 (gx10 egress, owner-side), #2576 (CI digest umbrella)
- Quota: core remaining 4596 at start
- Target: the hourly-master-picks defect recorded in T342 (run 51750107353)

## Verdict

hourly-master-picks - run 51750107353 (schedule, success) - GREEN_VERIFIED with defect, now root-caused and a fix proposed.

Verbatim runtime log lines (step "Aggregate signals"):

```
2026-12-25T07:49:11.7799113Z WARNING:signal_aggregator.aggregator_fixed:velocity_rsi: Remote fetch failed - signal_aggregator/strategies/rsi_velocity.py
2026-12-25T07:49:11.7948556Z WARNING:signal_aggregator.aggregator_fixed:velocity_zscore: Remote fetch failed - signal_aggregator/strategies/zscore_velocity.py
2026-12-25T07:49:11.8038775Z WARNING:signal_aggregator.aggregator_fixed:velocity_rsi: Local load failed - Extra data: line 1 column 3 (char 2)
2026-12-25T07:49:11.8068687Z WARNING:signal_aggregator.aggregator_fixed:velocity_zscore: Local load failed - Extra data: line 1 column 3 (char 2)
```

The run itself is green: the aggregator swallows both failures and marks the systems inactive, so no step fails.

## Root cause (verified in source at main)

`signal_aggregator/aggregator_fixed.py` lists the two velocity strategies as if they were data feeds:

- lines 117-118, `LOCAL_SYSTEM_PATHS`: `'velocity_rsi': 'signal_aggregator/strategies/rsi_velocity.py'` (same for zscore)
- lines 133-134, `REMOTE_URLS`: the same local `.py` path, which is not a URL

`fetch_system_signals()` therefore (a) tries `session.get()` on a scheme-less path, which aiohttp rejects, then (b) reads the same `.py` file and calls `json.loads()` on Python source. The file starts with a `"""` docstring, and `json.loads` parses `""` as the empty JSON string, then finds the third quote at column 3 - exactly `Extra data: line 1 column 3 (char 2)`.

They are Python strategy modules (`RSIVelocityCrossStrategy`, `ZscoreVelocityStrategy`, each exposing `generate_signal(symbol, price_data)` that needs OHLCV data), not JSON producers. The defect is old: the same four lines already appear in `reports/GHA_LATEST_RUN_LOG_AUDIT.json` from 2026-11-26.

## Verification

Local A/B harness (real `aggregator_fixed.py` + the two strategy files, `aiofiles` stubbed, `fetch_system_signals()` for both names):

- stock main: all four warnings reproduced; both systems `inactive`, 0 signals
- patched: no warnings; both systems `inactive`, 0 signals - behaviour otherwise unchanged

## Action

Opened PR #2759 (https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2759) removing the four bogus entries and documenting why. Not merged - the owner reviews it. A real wiring of these strategies would need a historical OHLCV feed and is out of scope.

## Not done

No merge, no workflow change, no issue comment, no other repo push. Badge backlog (~140 rows) untouched this tick.
