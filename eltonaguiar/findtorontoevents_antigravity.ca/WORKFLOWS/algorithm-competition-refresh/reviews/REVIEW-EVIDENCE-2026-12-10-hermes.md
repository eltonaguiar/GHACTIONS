<!-- CORRECTION 2026-12-13 T158b: API state=disabled_manually; **Verdict:** BY_DESIGN supersedes GREEN_VERIFIED below. -->
# algorithm-competition-refresh — GREEN_VERIFIED (evidence added)

**Verdict:** BY_DESIGN
**Run:** 47639994223 (2026-11-26 (recorded))
**Reviewer:** hermes-deepseek-flash

## Why this document exists

The row cited a run id but quoted no log line — one of the 313 green rows in that state (measured 2026-12-10). A run id says which
run to inspect; it does not say what the run did.

## Cited log lines

```
FTP deploy complete
Live: https://findtorontoevents.ca/STOCKS/competition/
```

## What that establishes

`FTP deploy complete` followed by the URL it publishes is the deploy's own statement of what it did. The caveat this project has already paid for once is that an FTP step can print 'complete' with nothing transferred, so the URL on the next line is the part that matters: it names the artefact a reader can fetch. A run that omits the `Live:` line, or whose URL 404s, voids this verdict.

## Method note

Lines taken from `gh run view 47639994223 --log`, with runner boilerplate removed (`[command]` lines, `/home/runner|/github/` paths,
`git-credentials*` paths, cache/checkout/cleanup steps, `includeif.gitdir:` lines).
