# backup-verify — re-evidence 2026-12-19 run 49483102061

- **Workflow:** `.github/workflows/backup-verify.yml` (schedule `34 6 15 * *`, workflow_dispatch)
- **Run:** 49483102061 — success — schedule on main — created 2026-12-15T06:53:30Z (2026-12-15 01:53:30 EST)
- **URL:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49483102061
- **Verdict:** GREEN_VERIFIED (held) — runtime log shows real verification output and terminal pass line; no `##[error]` in log zip (8,624 B).

## Verbatim runtime log lines (run 49483102061, excluding echoed `print(` source)

```
2026-12-15T06:54:05.3201510Z [backup-verify] trading_picks proxy: COUNT = 1064
2026-12-15T06:54:05.3201971Z [backup-verify] at_pick_outcomes proxy: COUNT = 52
2026-12-15T06:54:05.3202430Z [backup-verify] alpha_engine/data/recent_exits.json: OK (5.2 KB)
2026-12-15T06:54:05.3203170Z [backup-verify] alpha_engine/data/ml_health_status.json: OK (1.0 KB)
2026-12-15T06:54:05.3203682Z [backup-verify] audit_dashboard/data/pcg5_log.json: OK (508.0 KB)
2026-12-15T06:54:05.3206969Z [backup-verify] All checks PASSED.
```

## What this establishes — and what it does not

Establishes: the monthly schedule fired (prior reviews were dispatch-only), the job authenticated/read proxies and local files, and reached its terminal pass branch. Counts rose from the 2026-11-26 dispatch (1021/48 → 1064/52), consistent with live data growth.

Does not establish: restore actually succeeded against a target DB (script verifies/proxies and file presence); the 2026-12-09 zero-job storm was on a conflict-marker branch SHA, not main — unchanged, owner must not push that branch.

## Next run must show

Same terminal line `All checks PASSED.` (or a real `FAILURES DETECTED:` with failure) on the 2027-01-15 schedule; a green badge alone is insufficient.
