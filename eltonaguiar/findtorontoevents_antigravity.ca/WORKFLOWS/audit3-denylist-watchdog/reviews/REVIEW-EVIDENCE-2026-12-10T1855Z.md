# audit3-denylist-watchdog — GREEN_VERIFIED (runtime line, 2026-12-10)

**Verdict: GREEN_VERIFIED**  
The run asserts the denylist ledger is armed, recent and carrying kills — and passes all three.

## Run under review

- run id: `48609148967`  event: `schedule`  branch: `main`  conclusion: `success`
- created `2026-12-10T17:51:08Z`

## Cited log (verbatim, timestamped)

```
2026-12-10T17:51:43.6597057Z  "max_age_days_checked": 3.0
2026-12-10T17:51:43.6597256Z }
2026-12-10T17:51:43.6597447Z denylist healthy: armed, recent, and carrying kills
```

## What the conclusion says vs what the log shows

The log agrees with the badge and names the three conditions it checked. "Carrying kills" is the
part a badge-only review cannot see: a ledger that is armed and recent but empty would pass a
naive check, and this one printed the healthy line after asserting all three.

## What the next run must show

The same terminal line. If it prints `max_age_days_checked` but not `denylist healthy`, the
ledger has gone stale and the verdict drops to RED.
