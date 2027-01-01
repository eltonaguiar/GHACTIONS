# incidents-enhancements-nightly - badge re-evidencing (batch 15, 2026-12-31)

- **Verdict:** RED
- run: 52904647118 (schedule, main, failure, 2026-12-31T04:54:36Z)
- workflow: .github/workflows/incidents-enhancements-nightly.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T05:54:35.5797342Z Traceback (most recent call last):
2026-12-31T05:54:35.5824676Z pymysql.err.OperationalError: (1045, "Access denied for user '***_stocks'@'9.234.222.109' (using password: YES)")
```

## Mechanism

render_incidents_page.fetch_all dies on a pymysql 1045 for the runner IP 9.234.222.109 (same rotating-IP family as #1917); the two prior scheduled runs (12-30, 12-29) succeeded, so it is intermittent by runner IP rather than a code regression.

## Next run must show

next run must show the nightly run rendering the incidents/enhancements page with no 1045 - or a code change that pins/whitelists the runner IPs.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
