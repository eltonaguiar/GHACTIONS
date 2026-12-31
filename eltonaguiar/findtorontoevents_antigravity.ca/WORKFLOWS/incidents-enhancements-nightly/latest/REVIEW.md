# Badge batch 8 - incidents-enhancements-nightly - 2026-12-31

- **Verdict:** RED
- **Run:** 52904647118 (newest completed on main; conclusion failure, schedule, created 2026-12-31T04:54:36Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/incidents-enhancements-nightly.yml/runs?branch=main`); log read with `gh run view 52904647118 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`; every quoted line asserted verbatim as a substring of that log before writing.

## Cited runtime evidence (verbatim)

```log
2026-12-31T05:54:35.5824676Z pymysql.err.OperationalError: (1045, "Access denied for user '***_stocks'@'9.234.222.109' (using password: YES)")
2026-12-31T05:54:35.5924196Z ##[error]Process completed with exit code 1.
```

## Mechanism

render_incidents_page.py fetch_all() died at pymysql.connect with error 1045 Access denied for user '***_stocks'@'9.234.222.109' (using password: YES), then the job exited 1. This is the rotating-runner-IP 1045 class tracked as #1917, not a leaked credential. The prior review (2026-12-28) was green on run 52227551982; this is the newest completed run on main and it fails, so the green badge was stale.

## Next run must show

The render step must connect to MySQL without a 1045 and exit 0; a 1045 from yet another runner IP confirms the rotating-IP class rather than a bad password.
