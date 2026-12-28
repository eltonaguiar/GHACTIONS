# Run evidence re-check - audit-dashboard - run 52255873361

- Verdict: **GREEN_VERIFIED**
- Run: `52255873361` (schedule, main, 2026-12-28T08:21:52Z) resolved from this workflow's own `/actions/workflows/audit-dashboard.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T09:21:06.2972094Z [findtorontoevents.ca] findtorontoevents.ca: OK (84s, files uploaded so far=415, unchanged run_<ts> files not re-sent=98)
2026-12-28T09:23:44.4331856Z FTP deploy: 3/3 targets OK — every surface serves this run's payload
2026-12-28T09:23:55.5415620Z findtorontoevents.ca/audit: 200
```

- Note: all three FTP targets verified their surface, and the post-deploy live-URL check returned 200 for the audit pages.
- Next run must show: next run keeps 3/3 targets OK and the live-URL probe at 200

- reviewer: hermes-deepseek-flash / badge batch 101 2026-12-28T10:46Z
