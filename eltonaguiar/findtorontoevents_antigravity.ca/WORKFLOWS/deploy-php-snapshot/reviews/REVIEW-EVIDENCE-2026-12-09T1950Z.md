# deploy-php-snapshot — RED

**Runs:** 48330485169 (2026-12-09T14:58:46Z, `workflow_dispatch`, success) then 48330703533 (14:59:51Z, same event, **failure**)
**State:** active, `workflow_dispatch` only, no cron.

## This workflow was the corpus's one "dark" row

`tools/check_dark_workflows.py` reported `{"live": 435, "corpus": 454, "dark": 1}` with
`.github/workflows/deploy-php-snapshot.yml` as the single live workflow carrying no corpus entry. This
review is that entry.

## What fails

```
job deploy: failure
  FAILED STEP: Refuse credentials and lint every file (step 5)
Run set -euo pipefail
##[error]refusing to deploy deployed_snapshot/findstocks2_global/api/db_config2.sample.php - configuration stays on the host
##[error]Process completed with exit code 1.
```

The guard is doing what it was written to do — it refuses to publish a config file — but it fires on a
**`.sample.php`**, a file that by naming convention carries no credentials. Two readings, both supported
by the log:

1. the payload wrongly includes a sample config, so the deploy is refused; or
2. the guard's pattern is too broad and rejects sample files as if they were live configs.

Either way the observable state is: **the same manual trigger succeeded at 14:58 and failed at 14:59.**

## Cited log

```
FAILED STEP: Refuse credentials and lint every file
##[error]refusing to deploy deployed_snapshot/findstocks2_global/api/db_config2.sample.php - configuration stays on the host
##[error]Process completed with exit code 1.
```

## What the next run must show

Either the deploy skipping `*.sample.php` by name and completing, or the guard naming the file as a real
credential — not a `.sample`.
