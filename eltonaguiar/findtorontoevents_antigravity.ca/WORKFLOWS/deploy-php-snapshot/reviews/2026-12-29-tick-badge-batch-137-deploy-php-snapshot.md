# Badge batch 137 - deploy-php-snapshot

- **Verdict:** GREEN_VERIFIED
- **Run:** [48416044579](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48416044579) (latest completed from this workflow's OWN runs endpoint, conclusion success, workflow_dispatch, branch main, created 2026-12-09T22:03:40Z)
- **Reviewed:** 2026-12-30T03:30:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/deploy-php-snapshot.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/48416044579/jobs` (all steps success or skipped).

## Mechanism

Manual-dispatch deploy snapshot: lints every PHP file in the snapshot and rejects hardcoded credentials before deploying. php -l is clean on the last files processed.

## Cited runtime evidence (verbatim)

```log
No syntax errors detected in deployed_snapshot/live-monitor/api/daily_picks.php
```

## Caveat

Manual dispatch; the newest run is 2026-12-09, so the evidence is 3 weeks old and covers a snapshot, not a live deploy.

## What the next run must show

Re-dispatch before the next deploy to refresh evidence; a php -l error or credential grep hit would demote.
