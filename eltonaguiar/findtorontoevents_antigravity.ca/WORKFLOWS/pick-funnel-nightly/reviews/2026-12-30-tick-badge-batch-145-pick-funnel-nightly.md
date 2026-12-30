# Badge batch 145 - pick-funnel-nightly

- **Verdict:** GREEN_VERIFIED
- **Run:** [52680716315](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52680716315) (latest completed run from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-30T04:40:18Z = 2026-12-29 23:40:18 EST - conclusion success)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52680716315/logs`; every quoted line below taken verbatim from the raw runtime log (source-echo lines rejected).

## Mechanism

Nightly pick-funnel refresh: recomputes funnel/summary JSONs, commits them, pushes, then FTP-deploys the audit dashboard files and HTTP-verifies every uploaded URL.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T04:41:26.2353883Z [main 7430cb88] Pick funnel nightly refresh 2026-12-30 04:41 UTC [skip ci]
2026-12-30T04:41:34.9645892Z Push failed on attempt 1 (ref-lock race), extended backoff 9s...
2026-12-30T04:41:48.9028147Z Pushed successfully on attempt 2
2026-12-30T04:41:58.0856668Z 28 uploaded, 0 failed, 0 skipped (local missing)
```

## Caveat

None material: the only hiccup was a ref-lock race on push attempt 1, retried and pushed on attempt 2; all 28 FTP uploads verified live with HTTP 206 and matching byte sizes.

## What the next run must show

The same push and `28 uploaded, 0 failed` verify block on the next nightly run.
