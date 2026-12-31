# Badge batch 5 - spike-scanner - 2026-12-31

- **Verdict:** RED
- **Run:** 52999621837 (newest on main; conclusion failure, created 2026-12-31T16:28:13Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow spike-scanner.yml --branch main`; log read with `gh run view 52999621837 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
spike_scan rc=0 body={"ok":false,"error":"DB connection failed"}
##[error]server answered: {"ok":false,"error":"DB connection failed"} - if this is Unauthorized, reconcile secrets.LIVE_MONITOR_KEY with the server-side key. Ref #2324.
##[error]Process completed with exit code 1.
```

## Mechanism

The scan endpoint answered HTTP 200 with a JSON error body instead of {"ok":true}, so the workflow's grep gate exited 1. All three newest main runs failed. Unlike the 2026-12-16 review of this workflow (Cloudflare challenge page), the server now says `DB connection failed` — the upstream live-monitor database is down or its credentials are rejected, so no scan is produced.

## Next run must show

A run where the endpoint returns {"ok":true} and the workflow pushes fresh scan output.
