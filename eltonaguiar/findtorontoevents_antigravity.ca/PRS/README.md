# Pull requests

One folder per PR: `PRS/PR-<number>/` with `meta.json`, `body.md`, `checks.json`,
`REVIEW.md`.

`REVIEW.md` answers four questions only:

1. What defect does it claim to fix, and is that defect still present on `main`?
2. Does it fix it, or does it only relabel it?
3. What does it risk? (behaviour change, new red, ownership of a shared file)
4. Is it a **duplicate** of something already on `main` or of another open PR?

Point 4 is not optional. On 2026-12-08 four PRs were opened for defects that were already
fixed on `main` in the same day (the `safe_commit_push` PR-ref bug, the v7 pin floor, the
forward-progress horizon fixture, and the deploy-condition test). Each cost a review cycle.
Record the answer as:

```json
{"duplicate_of": null | "main:<sha>" | "#<pr>"}
```

in `meta.json` so a collector can answer "is this already fixed?" by reading the corpus
instead of querying GitHub.
