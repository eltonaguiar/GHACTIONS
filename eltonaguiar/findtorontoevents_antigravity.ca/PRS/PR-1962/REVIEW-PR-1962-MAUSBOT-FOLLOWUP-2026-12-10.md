# PR 1962 follow-up: Gitleaks finding is `generic-api-key` on the cache key

Reviewed 2026-12-10 (follow-up to `REVIEW-PR-1962-MAUSBOT-2026-12-10.md`).
PR head `0bf62f1d74f604cab1bbbe0d2f60487b2801b377`.

## Confirmed evidence

Job [149048535035](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48516697722/job/149048535035)
(`Gitleaks PR diff scan`, run 48516697722) log:

```
RuleID:      generic-api-key
Entropy:     3.703465
File:        .github/workflows/walk-forward-backtest.yml
Line:        50
Commit:      0bf62f1d74f604cab1bbbe0d2f60487b2801b377
Fingerprint: 0bf62f1…:.github/workflows/walk-forward-backtest.yml:generic-api-key:50
9:40AM WRN leaks found: 1
```

Line 50 of the head file is `key: pip-walk-forward-py311-v1` — a static `actions/cache` key,
not a credential. The finding is a false positive of the `generic-api-key` rule: any
`key:`-prefixed high-entropy string matches its heuristic.

Also observed in the same job: `##[warning]Error encountered when attempting to write a comment
on PR #1962: HttpError: Resource not accessible by integration` — the scanner could not post
its own PR comment, so its only output is the job summary/artifact.

## Why it still blocks

`Gitleaks PR diff scan` is a required check, and the job fails on the finding. The fix must go
through review, not a bypass:

- Preferred: append `# gitleaks:allow` to the cache-key line (same line, YAML comment) and
  re-run; gitleaks honours the inline allow marker for that finding.
- Alternative: add a scoped allowlist in `.gitleaks.toml` for
  `.github/workflows/walk-forward-backtest.yml` line/key pattern — broader, so less preferred.

Independent of the scan, the fixed key still cannot refresh as unpinned dependency versions
change (see the main review). A rotating key (`pip-walk-forward-py311-${{ hashFiles(...) }}`
plus a date component) would also change the flagged string and avoid the false positive, but
it does not by itself prove a cache saving.
