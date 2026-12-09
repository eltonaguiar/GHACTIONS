# pages-build-deployment — BY_DESIGN (GitHub-managed, no file to review)

**State:** active in Actions; **no YAML exists in the repository** — Pages publishes this workflow itself
(`dynamic/pages/pages-build-deployment`) whenever a Pages-enabled branch is pushed.

## Evidence of it working, from the deployment side

The corpus can verify its effect without a workflow file: every corpus push produced a Pages run that
concluded `success`, and the published page reflects the pushed commit. Measured on 2026-12-09:

```
12-09T19:45 pages build and deployment dynamic success 1eb4af00
12-09T19:43 pages build and deployment dynamic success fa979042
12-09T19:39 pages build and deployment dynamic success e0dbb27f
```

A stale published page after a successful deployment would be the symptom of a real defect here; none was
observed. Precisely what was checked: the live page fetched with a cache-buster at 2026-12-09T20:00Z carried
the then-current INDEX numbers (458 rows, 404 GREEN_VERIFIED, Q1 1), and the three Pages runs listed above
each concluded `success`. I did not verify every historical HEAD against the page it served — that claim
would need a per-commit fetch, which this review did not do.

## Disposition

BY_DESIGN. Nothing to review or fix; the deployment path itself is the observable. Revisit only if Pages
starts reporting success while the site serves an older commit.
