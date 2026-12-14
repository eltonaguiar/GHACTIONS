# deploy-battleground-ftp — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49190668580 (schedule, 2026-12-14T01:17:06Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T01:40Z

## Cited log lines

```
2026-12-14T01:17:36.8432783Z GitHub Pages:                        200
2026-12-14T01:17:36.8433066Z live on 3/3 hosts
```

## What this establishes

All three deploy targets returned HTTP 200 in the same run; the workflow's own failure branch ('none of the three hosts returned 200') did not fire.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`); log text read from the run's own log zip; source echoes (`[command]`, YAML bodies) excluded from the citations above.
