# Review: audit3-ledger

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51989761037 (2026-12-26 13:27:06 EST)
**Verdict: RED (external DNS: findtorontoevents.ca does not resolve; fetch step exits 1)** · batch 94

## Evidence

```
2026-12-26T19:23:33.9262169Z curl: (6) Could not resolve host: findtorontoevents.ca
2026-12-26T19:24:35.402...Z curl: (6) Could not resolve host: findtorontoevents.ca
2026-12-26T19:25:15.4089601Z ##[error]live dashboard_data.json unreachable
2026-12-26T19:25:15.4104492Z ##[error]Process completed with exit code 1.
```

## What it did

Job `ledger` ran 19:22:51Z -> 19:25:17Z. Checkout succeeded (30 s). Step 3 `Fetch live closed-pick ledger` retried
`curl -fsS --max-time 180 https://findtorontoevents.ca/audit/data/dashboard_data.json` four times (sleeps 10/20/30/40 s)
and every attempt failed with `Could not resolve host`, so the step printed `##[error]live dashboard_data.json unreachable`
and exited 1. Every downstream step (price backfill, audit2/audit3 ledger build, denylist assertion, commit, deploy) was
`skipped` - no ledger was written this tick.

The three previous runs on the same workflow succeeded: 51948002706 (12:30Z), 51909999032 (06:35Z), 51872375410 (00:41Z).

## Caveat

This is the 50webs DNS failure tracked as issue #2816, not a workflow defect: the same host resolves from this machine now.
The retry ladder is also expensive - first failure at 19:23:33Z, give-up at 19:25:15Z, ~100 s of sleeps after the host was
already known-unresolvable.

## Next run must show

A successful fetch line (`source generated_at=... closed=N`) and a committed ledger, not another `Could not resolve host`.
