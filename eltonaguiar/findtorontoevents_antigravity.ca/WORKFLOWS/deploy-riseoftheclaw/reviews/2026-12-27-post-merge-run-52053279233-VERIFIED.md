# deploy-riseoftheclaw: PR #2835 fix verified in production (post-merge run 52053279233)

- Date: 2026-12-27 (EST tick 22:58 on 2026-12-26)
- Workflow: `.github/workflows/deploy-riseoftheclaw.yml` (schedule)
- Fix PR: #2835 `fix(riseoftheclaw): retry state fetch and fail at the fetch, not the analyser` — MERGED 2026-12-27T03:35:29Z
- Verifying run: **52053279233** (schedule, main, created 2026-12-27T03:53:42Z, conclusion success) — first scheduled run after the merge
- Run id resolved from this workflow's OWN runs endpoint (`gh run list --workflow deploy-riseoftheclaw.yml`), not a neighbouring workflow.

## Evidence (verbatim runtime lines from `gh run view 52053279233 --log`)

Restore step now succeeds on the first attempt and the size guard passes:

```
deploy  Restore portfolio state for the quality gate  2026-12-27T03:56:45.5977597Z restored portfolio state: 3013628B
```

Atomic push succeeded on attempt 1:

```
deploy  Commit all scanner data (single atomic push)  2026-12-27T03:56:58.0680619Z Pushed successfully on attempt 1
```

Step conclusions for the run (`gh run view 52053279233 --json jobs`):

| step | conclusion |
|---|---|
| Restore portfolio state for the quality gate | success |
| Run Health Checks (run_check alias) | success |
| Commit all scanner data (single atomic push) | success |
| Upload artifact | success |
| Wait for the pages artifact to be addressable | success |
| Deploy to GitHub Pages (attempt 1) | success |
| Deploy to GitHub Pages (attempt 2 - retry after artifact-index lag) | skipped |
| Deploy to GitHub Pages (attempt 3 - final, fatal on failure) | skipped |
| Verify deployment | success |

Unlike the previous greens (attempt-2 retry masked), the deploy succeeded on **attempt 1** with the retry attempts skipped, and the state restore produced a real 3,013,628 B file instead of a 0 B stub.

## Verdict

GREEN_VERIFIED for the PR #2835 fix on run 52053279233. Caveat: the original defect was intermittent (13/60 failures in the preceding window), so this is one clean post-merge run, not a statistical all-clear — the next ticks should keep counting post-merge failures.

## Previous state (kept for history)

2026-12-27 pre-merge: RED — 13 of 60 schedule runs (2026-12-25T20:53Z..2026-12-27T02:16Z) failed, all 13 at `Run Health Checks` (state fetch 0 B -> stub discarded -> analyze_quality exit 1).
