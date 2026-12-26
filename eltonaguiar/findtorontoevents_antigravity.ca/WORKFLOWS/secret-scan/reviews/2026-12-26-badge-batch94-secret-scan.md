# Review: secret-scan

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51898515944 (2026-12-25 23:45:07 EST)
**Verdict: GREEN_VERIFIED (gitleaks ratchet: 0 new leaks in 30 commits; 365 tree findings are known baseline debt)** · batch 94

## Evidence

```
2026-12-26T04:47:54.7724578Z 4:47AM INF scanned ~2793035758 bytes (2.79 GB) in 1m17.1s
2026-12-26T04:47:54.7725439Z 4:47AM WRN leaks found: 365
2026-12-26T04:48:03.1585089Z 4:48AM INF no leaks found
2026-12-26T04:48:03.1759949Z Recent git commits scan: 0 finding(s) across 0 file(s)
```

## What it did

The job `Gitleaks tree + recent commits scan` ran 04:45:26Z -> 04:48:05Z (2m39s). Two legs, both with `--exit-code 0` by design:
- HEAD tree: 2.79 GB scanned in 77 s, **365 findings** (baseline debt; the step is literally named "legacy baseline debt warning").
- Last 30 non-merge commits: `28 commits scanned`, `no leaks found` (1.19 MB, 8.1 s), runtime summary `Recent git commits scan: 0 finding(s) across 0 file(s)`.

The second job `Gitleaks PR diff scan` was `skipped` (not a pull_request event) - not a failure.

## Caveat

The 365 tree findings are not cleared and can never turn this badge red because of `--exit-code 0`; the protection is only against *new* commits. That is a documented ratchet design, not a masked failure, but it means "green" here should not be read as "tree clean".

## Next run must show

The commit leg still at `0 finding(s)`, and the tree count not rising above 365 - a rising tree count is the signal that the ratchet is not holding.
