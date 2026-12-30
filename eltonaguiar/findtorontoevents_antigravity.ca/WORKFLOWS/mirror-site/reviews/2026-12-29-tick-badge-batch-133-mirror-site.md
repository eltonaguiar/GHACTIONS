# Badge batch 133 - mirror-site

- **Verdict:** GREEN_VERIFIED
- **Run:** [52648001327](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52648001327) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read from `gh run view 52648001327 --log`; workflow file read for masked steps.

## Mechanism

Full mirror cycle with a verified side effect: 6,632 files downloaded, uploaded to both GoDaddy and tdotevent.ca (50webs), fc/api/.env deployed, and the live check returned HTTP 301 from https://tdotevent.ca/. Cost note: the weekly cache key was a miss, so the whole tree was re-downloaded (run took ~10 min, 1.3 MB of log).

## Cited runtime evidence (verbatim)

```
2026-12-30T00:42:02.6200590Z Cache not found for input keys: site-mirror-2026-W53, site-mirror-
2026-12-30T00:47:24.6968795Z  Downloaded 6632 files
2026-12-30T00:51:34.3603555Z  Upload to tdotevent.ca complete
2026-12-30T00:51:35.8679148Z  https://tdotevent.ca/  HTTP 301
```

## What the next run must show

Cache restore hit (or a recorded reason for the miss), a file count in the same range, both upload-complete lines, and the live-check status.
