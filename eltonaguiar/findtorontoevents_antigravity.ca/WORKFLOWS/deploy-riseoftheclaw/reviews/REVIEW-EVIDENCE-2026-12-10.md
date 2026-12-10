# Review evidence — deploy-riseoftheclaw.yml — 2026-12-10 18:0xZ

**Status:** ACTIVE WORKFLOW, GREEN, but the "quality gate" step was a no-op.
**Verdict:** Two independent masked-failure defects confirmed at runtime; fix PR #2103 opened.
**Measured on:** run **48660371872**, `schedule`, sha `af4cb0c1`, concluded **success** at 2026-12-10T22:15Z.

## 1. Queue claim re-checked — half of it was already stale

The backlog entry said this workflow fails with *"No artifacts named github-pages"* **and** *"State file not found"*.

| claim | verdict on current main | evidence |
|---|---|---|
| `No artifacts named github-pages` | **STALE / fixed upstream** | `grep -c "No artifacts"` over the full 10,519-line log = **0**. The same run uploaded artifact `github-pages` (ID 16461424762, 52,293,108 B) and `Deploy to GitHub Pages` ran. A `Wait for the pages artifact to be addressable` step now exists (log line 10339: `attempt 1/15: 1 'github-pages' artifact(s) visible`). |
| `State file not found: …/claudes_test_state.json` | **CONFIRMED LIVE** | `deploy	Run Health Checks…	2026-12-10T22:18:02.2948411Z Error: State file not found: /home/runner/work/…/audit_dashboard/data/claudes_test_state.json` — in a **successful** run. |

## 2. Root cause of the masked failure — two independent causes

Both must hold for a green run with no quality data; both do.

**(a) The file is genuinely absent.** `audit_dashboard/data/claudes_test_state.json` is gitignored (`.gitignore:469`). Nothing in `deploy-riseoftheclaw.yml` fetches or bootstraps it. Only `audit-hourly-update.yml:34` and `deploy-competition-to-site.yml:46` call `tools/bootstrap_claudes_test_state.py`. Verified: `git ls-tree -r FETCH_HEAD audit_dashboard/data` lists `…/seeds/claudes_test_state_min.json` (486 B) and `…/seeds/claudes_test_dashboard_min.json`, **not** the live state.

**(b) `analyze_quality.py` could not fail.** Lines 139-146:

```python
def main():
    try:
        ...
    except Exception as exc:
        print(f"Error: {exc}")      # stdout, then falls off the end -> exit 0
```

The workflow guards with `python audit_dashboard/analyze_quality.py || { echo "::error::…"; exit 1; }`. Since the process always exits 0, **that guard has never been able to fire**.

This matters beyond this workflow: `updates/2026-12-04-gha-silent-mask-fix.md:15` records the line as already remediated ("`|| echo "non-fatal"` → Quality gate never runs"). The guard text was changed; the exit code was not. The fix was inert.

## 3. Reproduced offline

| case | exit before | exit after | output |
|---|---|---|---|
| state absent | **0** (`Error: …` on stdout) | **1** | stderr `Error: State file not found: …` |
| malformed JSON | **0** | **1** | stderr `Expecting property name…` |
| seed, 486 B | 0 | 0 | `No closed trades to analyse.` |
| live state, 2,707,723 B | 0 | 0 | full report |

`curl -fsS https://findtorontoevents.ca/audit/data/claudes_test_state.json` → **200, 2,707,723 bytes**, 29 portfolios, 422 closed trades. That is the only source that yields a real verdict; the committed seed would give `No closed trades to analyse` + exit 0, i.e. a third false pass.

## 4. What the gate says once it actually runs

```
Total closed trades : 422    Wins / Losses : 125 / 297
Win rate            : 29.62%      Avg PnL / trade : -0.9505%
Median PnL          : -0.4648%    StdDev          : 5.4416%
Total net P&L       : $-4225.10
Verdict             : NEEDS IMPROVEMENT  (expectancy NEGATIVE)
Exit reasons        : SL 350 (82.9%) | TP 35 (8.3%) | TIME_EXIT 24 (5.7%) | MAX_HOLD 12 | TRAIL 1
```

## 5. Fix opened

PR **#2103** — `fix/quality-gate-state-restore`, 2 files, +32/−3:

1. `audit_dashboard/analyze_quality.py` — `main() -> int`, errors to **stderr**, `return 1`; `raise SystemExit(main())`.
2. `.github/workflows/deploy-riseoftheclaw.yml` — new step *Restore portfolio state for the quality gate* inserted directly before the health check, reusing the fetch + `10240` B size guard proven in `claudes-test-portfolios.yml:44-59`.

YAML re-parsed; step order confirmed `Run Signal Tracker → Restore portfolio state → Run Health Checks → …`. PR read back via API: `mergeable: true`, exactly those two files.

## 6. Not fixed / deliberately out of scope

- `audit_dashboard/data/heartbeat_log.txt` is frozen at `--- Heartbeat 2026-03-26T07:28:18 ---` and is `cat`-ed into the log as if current. Separate defect.
- The gate's own conclusion (29.62% WR, negative expectancy) is a **strategy** finding, not a CI finding; #2103 only stops the pipeline from hiding it.
- Behaviour change: this workflow can now go red where it previously stayed green. Intentional.
