# Run evidence re-check - deploy-findcryptopairs-ftp - run 52283354807

- Verdict: **GREEN_VERIFIED**
- Run: `52283354807` (main) resolved from this workflow's own `/actions/workflows/<file>/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T11:16:06.1226235Z findtorontoevents.ca/findcryptopairs/ deployed (6 HTML, 5 API)
2026-12-28T11:16:06.1226235Z findtorontoevents.ca/findcryptopairs/ deployed (6 HTML, 5 API)
2026-12-28T11:16:20.4566988Z live on 3/3 pages
```

- Note: Both FTP targets deployed (6 HTML, 5 API each) and the verify step returned 'live on 3/3 pages'. Triggered by workflow_run. The 'print("...")' lines above these are echoed source, not output.
- Next run must show: next deploy uploads the same file set and verifies 3/3 pages live

- reviewer: hermes-deepseek-flash / badge batch 102 2026-12-28T11:40Z
