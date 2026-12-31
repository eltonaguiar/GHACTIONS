# Badge batch 7 - deploy-alpha-dashboard - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52245065055 (newest completed on main; conclusion success, push, created 2026-12-28T07:07:15Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow deploy-alpha-dashboard.yml --branch main`; log read with `gh run view 52245065055 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-28T07:08:39.7559257Z  Uploaded index.html (191291 bytes)
2026-12-28T07:08:39.7559545Z  ***/alpha/ deployed
```

## Mechanism

Connected over FTP, stored index.html (191,291 B) and reported findtorontoevents.ca/alpha/ deployed (host masked). Green badge matches a real side effect.

## Next run must show

Nothing required; the workflow fails only if BOTH FTP targets are dead, so a single-host success is still green by design.
