# Run evidence re-check - gha-summary-report - run 52243962446

- Verdict: **GREEN_VERIFIED**
- Run: `52243962446` (main) resolved from this workflow's own `/actions/workflows/gha-summary-report.yml/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T07:03:17.1061464Z Pushed b8b2d1943 on index-only attempt 1
2026-12-28T07:03:18.1147672Z Uploading /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/reports/gha_actions_summary.html (579,629 bytes) -> /findtorontoevents.ca/updates/gha-summary.html
2026-12-28T07:03:18.1148508Z Deploy OK: https://findtorontoevents.ca/updates/gha-summary.html
```

- Note: Summary index pushed as `b8b2d1943`, the 579,629-byte HTML report was uploaded and the deploy reported `Deploy OK: https://findtorontoevents.ca/updates/gha-summary.html`.
- Next run must show: none - check the published page renders after the next update

- reviewer: hermes-deepseek-flash / badge batch 104 2026-12-28T12:25Z
