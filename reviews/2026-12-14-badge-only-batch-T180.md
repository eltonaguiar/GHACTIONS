# badge-only batch T180 — 2026-12-14T14:20Z (2026-12-14 10:05 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: next 8 rows in the class `verdict_note == 'parallel review: recent runs success'` with no
`last_verified_run_id` (146 rows in `data/workflows.json`), alphabetically from `forward-ledger-sync`
(cursor left by batch T179). Next cursor after this batch: `funding-rate-collector`.

Every scheduled run id was resolved from that workflow's own `/actions/workflows/{file}/runs` endpoint
(none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.
No `##[error]` or `Traceback` in any of the eight logs.

| slug | workflow id / state | run | created | verdict | cited line (runtime) |
|---|---|---|---|---|---|
| **forward-ledger-sync** | 432074150 / active | 49221728469 | 2026-12-14T05:44:49Z | **GREEN_VERIFIED** | `2026-12-14T05:45:15.3989914Z payload generated_at=2026-12-14T05:12:51.095000+00:00 recent_closed=3500` |
| **forward-observations-ingest** | 424166127 / active | 49290290062 | 2026-12-14T12:50:59Z | **GREEN_VERIFIED** | `2026-12-14T12:51:45.1900723Z this run: admissible=1 added=0 duplicates=1` |
| **forward-test-new-strategies** | 282048508 / active | 49290403522 | 2026-12-14T12:51:37Z | **BY_DESIGN** | `2026-12-14T12:52:52.8739607Z ##[warning]Strategy generation is FROZEN on a P0 item - skipping new-strategy work this run (P0 list above)` |
| **forward-tracking-v2** | 281984112 / active | 49299341584 | 2026-12-14T13:38:59Z | **GREEN_VERIFIED** | `2026-12-14T13:41:23.0211421Z [main 926da2c5] Update forward tracking stats [skip ci]` |
| **forward_test** | 281985883 / active | 49290344364 | 2026-12-14T12:51:17Z | **GREEN_VERIFIED** | `2026-12-14T12:52:50.8915866Z   Completed in 4.7s | Saved: alpha_engine/data/survivor_backtest_results.json` |
| **fred-macro-refresh** | 282046147 / active | 49292659901 | 2026-12-14T13:03:57Z | **GREEN_VERIFIED** | `2026-12-14T13:04:41.8594896Z Wrote .../tools/data/fred_macro_context.json` |
| **full-site-js-errors** | 445561558 / active | 49228283117 | 2026-12-14T06:35:56Z | **GREEN_VERIFIED** | `2026-12-14T06:40:18.2538914Z   57 passed (3.0m)` |
| **full-suite-timing** | 445117792 / active | 49257653508 | 2026-12-14T09:45:52Z | **SILENT_FAILURE** | `2026-12-14T09:47:21.3162047Z | pytest summary | 10 skipped, 1 error in 15.41s |` |

## The false green

**full-suite-timing — green nightly while the measurement aborts at collection and publishes no duration.**
Run 49257653508 (schedule, success) has `continue-on-error: true` on the job, so a non-zero measurement never
reds the badge. Its own log says `pytest summary | 10 skipped, 1 error in 15.41s |`, `collection aborted | yes
(1 error(s)) |`, `[timing] exit code 2, wall clock 17.3 s, timed_out=False, failures=1`, and
`##[warning]measurement exited 3 (1=pytest failures, 2=budget exceeded, 3=no measurement). Non-blocking`.
The blocker is `tests/test_incubator_gate_contract.py`: `environment / ModuleNotFoundError — ERROR
tests/test_incubator_gate_contract.py - ModuleNotFoundError: No module named 'incubator.shared_infra';
'incubator' is not a package`. Recurrence: 49094043933 (2026-12-13, `10 skipped, 1 error in 16.84s`) and
48959067634 (2026-12-12, `14.99s`) identical. Last good measurement: run 48756721915 (2026-12-11 09:43Z)
`12 failed, 10585 passed, 484 skipped, 2 xfailed, 1 xpassed, 4 warnings in 301.60s (0:05:01)` — that was before
commit 22e31de5 (2026-12-11T19:52:29Z, #2180) added the test and `incubator/shared_infra`. The Consistency Guards
workflow sees the same error (`11270 tests collected, 1 error in 19.79s`, `ERROR tests/test_incubator_gate_contract.py`)
but tolerates it and still runs 147 selected tests; the timing job aborts and loses its whole purpose (issue #1551).
At current HEAD 3995f45a a local `--collect-only` of that test collects 13 tests, so the failure is CI import-path
shadowing rather than a missing repo file. Issue #2296.

## Other rows

- **forward-ledger-sync**: payload 3500 recent_closed, 0.5h old; benchmark 28.8 KB / 1162 bars; `forward_clock.json`
  written (4 strategies, 13 ledger rows, 11/152 windows); commit `010827a1` (+8/-8); pushed attempt 1.
- **forward-observations-ingest**: `ledger rows=493`, `this run: admissible=1 added=0 duplicates=1`; script explicitly
  notes 1 of 1 admissible row already in ledger, duplicates only (the assert is `n_admissible > 0`). No write expected.
- **forward-test-new-strategies**: **BY_DESIGN** — P0 freeze gate (E11/E13/E14) prints `::warning::Strategy generation
  is FROZEN on a P0 item` and skips; `No changes to commit`. Data file last commit 6de41059 on 2026-11-19T06:48Z
  (25 days); gate was deliberately converted from red to skip — owner should close P0 or disable the 6h schedule.
- **forward-tracking-v2**: imported 10+38+14+7+1+12+9 signals; commit `926da2c5` → pushed as `331cfee32`
  (`forward_stats.json` +8/-8); artifact `forward-tracking-db` 8328 B; pushed attempt 1. The echoed
  `::error::Failed to push` is YAML source, not runtime.
- **forward_test**: 29 strategies x 23 symbols; `Completed in 4.7s | Saved: ...survivor_backtest_results.json`;
  commit `0a29de0e` (2 files, +5115/-785; new `results/survivor_backtest_20261214_125251.json`); artifact 299574 B;
  pushed attempt 2 after fetch-first reject. `##[warning] CIRCUIT BREAKERS TRIGGERED` lists 12 check failures across
  9 strategies (ema_crossover_trend WR 43.7%, kama_adaptive_trend WR 26.2%/PF 0.97, volatility_anchor_fade PF 0.67,
  kama_pullback_continuation WR 32.2%, donchian_adx_breakout WR 41.2%, short_term_return_reversal WR 44.2%/PF 0.76,
  vwap_volume_mean_reversion WR 43.4%/PF 0.81, kama_mean_reversion PF 0.87, autocorr_reversion PF 0.87) — informational.
- **fred-macro-refresh**: 7 indicators fetched OK (DFF 4.14, T10Y2Y 0.14, UNRATE 4.0, CPIAUCSL 337.196,
  DTWEXBGS 124.5892, VIXCLS 26.23, BAMLH0A0HYM2 3.76); `Wrote .../tools/data/fred_macro_context.json`, macro_regime
  `tight_high_vix`; commit `4af20ea66` (+1/-1); pushed attempt 1.
- **full-site-js-errors**: schedule run 49228283117 (06:35:56Z): `57 passed (3.0m)`, `1 skipped`; PASS lines all
  HTTP 200 with 0 error(s). Latest run overall is PR 49275741230 success.

## Verification

8/8 rows resolved from their own workflow runs endpoint; 8/8 cited lines asserted as exact substrings of the
ANSI-stripped logs (8 logs downloaded, zero `##[error]`/`Traceback`); issue #2296 opened and read back; source-echo lines rejected. Corpus validator
run before push.
