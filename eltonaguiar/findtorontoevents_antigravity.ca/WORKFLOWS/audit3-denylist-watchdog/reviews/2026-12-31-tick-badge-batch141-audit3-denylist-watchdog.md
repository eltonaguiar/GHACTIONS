# Badge batch 141 - audit3-denylist-watchdog

- **Verdict:** GREEN_VERIFIED
- **Run:** [52911253901](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52911253901) (latest completed from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T05:49:31Z, head e85910c2, attempt 1)
- **Reviewed:** 2026-12-31 00:53:56 EST by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/audit3-denylist-watchdog.yml/runs` via `gh run list --workflow audit3-denylist-watchdog.yml`; job log read from `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/<job>/logs`; every quoted line asserted as a verbatim substring of the raw (ANSI-stripped) log; source-echo lines rejected.

## Mechanism

Reads the audit3 kill ledger, checks it is armed, recent (within max age) and non-empty, and prints a health verdict.

## Cited runtime evidence (verbatim)

```log
"note": "loaded audit3_ledger.json: 6 KILL strategy cells, 8 KILL symbol cells, 1 KILL classes, 0.2d old",
"age_days": 0.214,
denylist healthy: armed, recent, and carrying kills
```

## Caveat (measured, not assumed)

Read-only watchdog: no commit or push is expected. It verifies ledger freshness and content, not that any downstream consumer honours the denylist.

## What the next run must show

Nothing required; keep printing the ledger age and kill counts.
