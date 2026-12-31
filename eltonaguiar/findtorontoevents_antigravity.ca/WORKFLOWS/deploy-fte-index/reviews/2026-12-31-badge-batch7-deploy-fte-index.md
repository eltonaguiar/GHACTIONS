# Badge batch 7 - deploy-fte-index - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52897847509 (newest completed on main; conclusion success, workflow_run, created 2026-12-31T03:59:38Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow deploy-fte-index.yml --branch main`; log read with `gh run view 52897847509 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31T04:00:35.6865124Z Uploaded TORONTOEVENTS_ANTIGRAVITY/index.html -> /findtorontoevents.ca/index.html (365585 bytes)
2026-12-31T04:00:35.6865946Z Uploaded events.json -> /findtorontoevents.ca/events.json (27464205 bytes)
2026-12-31T04:00:35.6869118Z Core site deploy complete
```

## Mechanism

Uploaded index.html (365,585 B), events.json (27,464,205 B to both / and /next/), next/.htaccess and last_update.json, then printed 'Core site deploy complete'. Green badge matches a real side effect. Caveat: the three newest runs (52912523258, 52909163647, 52906509267, 2026-12-31 05:10-06:00Z) concluded skipped - the job-level `if` requires the upstream 'Scrape events' workflow_run to have concluded success - so this review cites the newest run that actually executed.

## Next run must show

Nothing required for the deploy itself; a skipped run is not a failure, but a long skipped streak means the upstream scrape is concluding non-success and the site is not being refreshed.
