# deploy-competition-to-site — GREEN_VERIFIED

**Run:** 48394003271 (2026-12-09, workflow_run/dispatch, `main`, conclusion: success)

## Cited log

```
=== Deploying Algorithm Competition Arena to findtorontoevents.ca ===
ftp host source: set; user: set; pass: set
Upload complete
=== Deployed to findtorontoevents.ca ===
Upload to tdotevent.ca complete
=== Mirrored audit files to tdotevent.ca ===
```

Both target sites report a completed upload, and the credentials are printed as `set` rather than echoed —
the secrets are not in the log.

## Why this row is worth the review effort

It is the second-busiest workflow in the corpus (1,013 runs) and it deploys to **two** hosts from one job.
"The site is up" is its side effect; a green run with `Upload complete` twice is about as direct as evidence
gets here.

## What it still does not prove

`Upload complete` is the uploader's own claim. Nothing in the log reads a deployed file back, so a silent
serve-side failure (wrong permissions, cached page) would still look green. The per-file read-back that
`deploy-php-snapshot` attempts for its own surface is the stronger pattern.

## What the next run must show

`Upload complete` for both hosts, plus a fetched URL returning 200 if read-back is added.
