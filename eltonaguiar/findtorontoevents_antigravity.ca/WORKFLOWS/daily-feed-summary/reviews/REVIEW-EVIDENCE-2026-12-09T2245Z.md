# daily-feed-summary — GREEN_VERIFIED

**Run:** 48395223849 (2026-12-09T20:13:53Z, `schedule`, `main`, conclusion: success)

## Cited log

```
FTP deploy complete: daily-feed/data/summary.json
Skipping git commit (only on the hour). FTP deploy done.
```

## What this row contributes to /audit

It produces `daily-feed/data/summary.json` and publishes it over FTP on every run, while committing to git only on
the hour. That split is deliberate and it is the reason this workflow is cheap: the artefact reaches the site
immediately, and the repository is not rewritten 24 times a day for a file whose history nobody diffs.

## Caveat

`FTP deploy complete` is the uploader's claim; nothing reads the file back over HTTP, so a permissions or cache
problem on the host would still look green here. The same weakness was noted for
`deploy-competition-to-site`, which at least deploys to two hosts so a single-host failure is more visible.

## What the next run must show

`FTP deploy complete` on off-hours and a git commit on the hour. If the hourly commit stops appearing while the FTP
line keeps printing, the summary is being published but never versioned — worth catching early.
