# Badge batch 7 - torontoevent-deploy-riseoftheclaw - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 53020291223 (newest completed on main; conclusion success, schedule, created 2026-12-31T18:51:20Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow torontoevent-deploy-riseoftheclaw.yml --branch main`; log read with `gh run view 53020291223 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31T18:55:20.4378348Z  Deployed 67 files to *** in 32.6s
2026-12-31T18:55:32.3214893Z  Deployed 67 files to findtorontoevents.ca (50webs)
2026-12-31T18:55:32.3394965Z primary_deployed=success
2026-12-31T18:55:32.3395419Z mirror_deployed=success
```

## Mechanism

The pipeline ran ('Pipeline complete v11.0 81 algorithms'), then 67 files were deployed to both the primary host and the findtorontoevents.ca (50webs) mirror, and the post-deploy verification printed primary_deployed=success and mirror_deployed=success. Skipped symbols (MATIC-USD, POL-USD, ROKU) and 0 validated cointegration pairs are data-availability warnings, not failures.

## Next run must show

Nothing required; if the verify step ever prints primary_deployed=failed while the job stays green, that is the masked-failure case to chase.
