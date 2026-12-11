# Badge-only greens, batch H — adjudicated from the run logs (2026-12-11 07:05 EST)

Eight scheduled workflows the fleet snapshot carries as GREEN with no log evidence. Every row was
adjudicated by resolving the run id from that workflow's OWN `actions/workflows/<file>/runs` endpoint
(`branch=main`), then reading `gh run view --log` and quoting a timestamped runtime line. Source echoed
into the log (`print(`, `def `, `f"`, leading `#`, `sys.exit(`) was rejected, not quoted.

| workflow | run id | event | VERIFIED verdict | deciding runtime line |
|---|---|---|---|---|
| `audit-hourly-update` | 48773136132 | schedule | GREEN_VERIFIED | `[main a29c2128] audit: hourly update 2026-12-11 11:27 UTC [skip ci]` / `Pushed successfully on attempt 1` |
| `audit-impact-tracker` | 48728559778 | schedule | GREEN_VERIFIED | `[main d323bf98] Audit impact tracker update 2026-12-11 06:29 UTC [skip ci]` / `3 files changed, 183 insertions(+), 221 deletions(-)` / `Pushed successfully on attempt 1` |
| `audit3-denylist-watchdog` | 48776829458 | schedule | GREEN_VERIFIED | `denylist healthy: armed, recent, and carrying kills` / `loaded audit3_ledger.json: 8 KILL strategy cells, 14 KILL symbol cells, 2 KILL classes, 0.2d old` |
| `audit3-evidence` | 47758436650 | schedule (weekly) | GREEN_VERIFIED | `1 file changed, 64292 insertions(+), 30203 deletions(-)` / `uploaded audit_dashboard/data/audit3_evidence.json -> /findtorontoevents.ca/audit3/audit3_evidence.json` |
| `audit3-health` | 48721088272 | schedule | GREEN_VERIFIED | `ledger generated_at=2026-12-11T00:54:02.529057+00:00 classes=6 coverage_mode=canonical scored=9545` |
| `auto-retire-daily` | 48752657300 | schedule | BY_DESIGN (dry-run) | `AUTO_RETIRE_APPLY=0 (DRY-RUN)` / `Strategies evaluated: 134` / `Quarantine candidates (10):` |
| `auto-shutdown-monitor` | 48744203140 | schedule | **SILENT_FAILURE** | `TypeError: pymysql.connections.Connection() got multiple values for keyword argument 'connect_timeout'` in `tools/backfill_null_pnl.py`, swallowed by `| tail -5 || true` |
| `automated-reporting` | 48747996494 | schedule | GREEN_VERIFIED | `HTML report saved: reports/daily/latest.html` / `Artifact daily-report-242 has been successfully uploaded! Final size is 123825 bytes` |

## 1. `audit-hourly-update` — GREEN_VERIFIED

Run 48773136132, `schedule`, 2026-12-11T11:26:51Z → 11:27:33Z (42 s):

```
2026-12-11T11:27:26.3025746Z [main a29c2128] audit: hourly update 2026-12-11 11:27 UTC [skip ci]
2026-12-11T11:27:26.3026148Z  2 files changed, 6 insertions(+), 5 deletions(-)
2026-12-11T11:27:29.1223761Z === Push attempt 1/8 (budget 270s) ===
2026-12-11T11:27:32.8626993Z Pushed successfully on attempt 1
```

Real work: `updates/index.html` regenerated and committed.

Side fact worth carrying: this workflow's helper prints **`budget 270s`**, while the low-score-tracker
helper in PR #2121 prints `budget 360s`. The budget is a per-workflow argument, not one global constant,
so the earlier issue text that treated 360 s as universal was over-general.

## 2. `audit-impact-tracker` — GREEN_VERIFIED

Run 48728559778, `schedule`, 2026-12-11T06:28:24Z:

```
2026-12-11T06:29:10.3823528Z [main d323bf98] Audit impact tracker update 2026-12-11 06:29 UTC [skip ci]
2026-12-11T06:29:10.3823849Z  3 files changed, 183 insertions(+), 221 deletions(-)
2026-12-11T06:29:17.6966536Z Pushed successfully on attempt 1
```

The step body carries its own 3-attempt loop around `safe_push.sh`; it never entered the loop because
`safe_push.sh` succeeded on attempt 1. Two nested retry ladders (3 here, 8 inside the helper) — harmless,
but it means the outer loop is dead weight on the happy path.

## 3. `audit3-denylist-watchdog` — GREEN_VERIFIED

Run 48776829458, `schedule`, 2026-12-11T11:50:39Z:

```
2026-12-11T11:51:10.5557081Z  "note": "loaded audit3_ledger.json: 8 KILL strategy cells, 14 KILL symbol cells, 2 KILL classes, 0.2d old",
2026-12-11T11:51:10.5557914Z  "age_days": 0.211,
2026-12-11T11:51:10.5558128Z  "n_strategy_kills": 8,
2026-12-11T11:51:10.5559708Z denylist healthy: armed, recent, and carrying kills
```

The assertion has teeth: `--max-age-days 3` against a 0.21-day-old ledger, `--min-strategy-kills 1`
against 8. A stale or unarmed ledger exits non-zero.

## 4. `audit3-evidence` — GREEN_VERIFIED (weekly)

Run 47758436650, `schedule`, 2026-12-07T05:43:44Z — the newest run, because the cron is weekly:

```
2026-12-07T05:44:25.8223225Z [main c40937ee] chore(audit3): refresh evidence registry [skip ci]
2026-12-07T05:44:25.8223807Z  1 file changed, 64292 insertions(+), 30203 deletions(-)
2026-12-07T05:44:28.5532983Z pushed on attempt 1
2026-12-07T05:44:29.9969762Z uploaded audit_dashboard/data/audit3_evidence.json -> /findtorontoevents.ca/audit3/audit3_evidence.json
2026-12-07T05:44:29.9970941Z uploaded audit_dashboard/audit3.html -> /findtorontoevents.ca/audit3/index.html
```

Both halves (registry commit + FTP deploy) executed; FTP_HOST/USER/PASS were present (printed `***`).

## 5. `audit3-health` — GREEN_VERIFIED (read-only)

Run 48721088272, `schedule`, 2026-12-11T05:29:48Z:

```
2026-12-11T05:30:21.6906287Z denylist healthy: armed, recent, and carrying kills
2026-12-11T05:30:21.7345071Z ledger generated_at=2026-12-11T00:54:02.529057+00:00 classes=6 coverage_mode=canonical scored=9545
2026-12-11T05:30:21.7346122Z verdicts: {'n_proven': 0, 'n_candidate': 0, 'n_weak': 55, 'n_kill': 8}
2026-12-11T05:30:21.9434899Z denial rows: 4245 | first 2026-11-19T21:04:52Z | last 2026-12-11T05:10:36Z
```

`permissions: contents: read` — it cannot commit, by design. Hard-fail steps (denylist armed, ledger
parses, coverage mode canonical, freshness) all passed.

**Observation, not a defect:** `n_proven=0` across 9,545 scored rows — 8 kills, 55 weak, zero proven.
That is the honest state of the alpha book, not a broken workflow, and it is why the freeze manifest
lists E11/E13/E14 as open P0s.

## 6. `auto-retire-daily` — BY_DESIGN (dry-run)

Run 48752657300, `schedule`, 2026-12-11T09:17:18Z:

```
2026-12-11T09:17:49.9301372Z dashboard_data.json: 134 systems, generated_at=2026-12-11T05:00:40.696427+00:00
2026-12-11T09:17:50.2016499Z AUTO_RETIRE_APPLY=0 (DRY-RUN)
2026-12-11T09:17:50.2017173Z Strategies evaluated: 134
2026-12-11T09:17:50.2017630Z Quarantine candidates (10):
2026-12-11T09:17:50.2018715Z   - QUARANTINE crypto_signal_engine: WR 13.6% < 35% after 88 trades
```

The green badge is honest about *evaluating* — and the workflow header states plainly that
`vars.AUTO_RETIRE_APPLY` does not exist and that `default: "0"` is the deliberate fail-safe. So this is
BY_DESIGN, not a silent failure: 10 candidates are printed every day and no candidate is ever written
to `quarantine_manifest.json`. Whether that is the behaviour the owner wants is a policy question for
the owner, not a bug to "fix" by flipping a variable.

## 7. `auto-shutdown-monitor` — SILENT_FAILURE in step 1, monitor itself ran

Run 48744203140, `schedule`, 2026-12-11T08:22:11Z. The step named *Backfill NULL pnl_pct + closed_at*
runs `python3 tools/backfill_null_pnl.py 2>&1 | tail -5 || true`, which hides the traceback:

```
2026-12-11T08:23:04.0195131Z   File "/home/runner/work/.../tools/backfill_null_pnl.py", line 29, in connect
2026-12-11T08:23:04.0195758Z     return pymysql.connect(
2026-12-11T08:23:04.0196372Z TypeError: pymysql.connections.Connection() got multiple values for keyword argument 'connect_timeout'
2026-12-11T08:23:06.1855944Z closed_at backfill: 29118 rows
```

Root cause, read from `origin/main`: `tools/db_env.get_stocks_creds()` returns a dict that already
contains `"connect_timeout": 30` and `"read_timeout": 60`; `backfill_null_pnl.connect()` then passes
`connect_timeout=15` again. The script has therefore never connected since it moved to
`get_stocks_creds()` — every daily run dies at line 29 and the step still exits 0.

The inline `closed_at` backfill in the same step is unaffected (29118 rows) because it builds the
connection itself.

Second defect in the same file: the alert is
`if grep -q "HARD_STOP" /tmp/monitor_report.txt; then echo "::warning::HARD_STOP sources detected"; fi`
— a warning, never a non-zero exit. This run printed `Problems: 20` out of `37 sources checked` and
nothing upstream would have noticed.

## 8. `automated-reporting` — GREEN_VERIFIED

Run 48747996494, `schedule`, 2026-12-11T08:47:20Z:

```
2026-12-11T08:50:05.8708396Z HTML report saved: reports/daily/latest.html
2026-12-11T08:50:06.2701377Z  3 files changed, 46 insertions(+), 4 deletions(-)
2026-12-11T08:50:10.8226069Z Pushed successfully on attempt 1
2026-12-11T08:50:11.0298984Z With the provided path, there will be 260 files uploaded
2026-12-11T08:50:12.7056589Z Artifact daily-report-242 has been successfully uploaded! Final size is 123825 bytes. Artifact ID is 16502136566
```

Report regenerated, committed, pushed, and the artifact finalized. Green is earned.

## Tally

6 GREEN_VERIFIED · 1 BY_DESIGN (dry-run) · 1 SILENT_FAILURE (one masked step + a never-failing alert).
The one actionable item is `auto-shutdown-monitor` step 1 / `tools/backfill_null_pnl.py` line 29 —
same class as the `**get_stocks_creds()` duplicate-kwarg collisions in `audit_bug_investigation.py`.
