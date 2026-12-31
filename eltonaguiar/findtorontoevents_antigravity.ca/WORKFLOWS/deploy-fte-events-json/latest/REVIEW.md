# Badge batch 7 - deploy-fte-events-json - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52912523273 (newest completed on main; conclusion success, workflow_run, created 2026-12-31T06:00:25Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow deploy-fte-events-json.yml --branch main`; log read with `gh run view 52912523273 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31T06:00:33.3864558Z Deployed next/events.json (27650109 bytes) to findtorontoevents.ca
2026-12-31T06:00:34.2267046Z Deployed metadata.json to /, /next/, /data/, /TORONTOEVENTS_ANTIGRAVITY/
```

## Mechanism

Uploaded next/events.json (27,650,109 B) plus last_update.json and metadata.json to four remote roots, each confirmed by its own printed line. Green badge matches a real side effect.

## Next run must show

Nothing required; a payload that stops being uploaded would leave the previous JSON served, so the printed byte size is the thing to watch.
