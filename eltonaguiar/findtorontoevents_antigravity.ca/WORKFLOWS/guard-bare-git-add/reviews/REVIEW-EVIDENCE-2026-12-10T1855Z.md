# guard-bare-git-add — GREEN_VERIFIED (runtime line, 2026-12-10)

**Verdict: GREEN_VERIFIED**  
The guard runs its 29 unit tests and then scans the live tree; the scan's own terminal line is the
verdict, and the earlier "1 violation(s)" is its `bad.yml` fixture, not the repo.

## Run under review

- run id: `48618143716`  event: `pull_request`  branch: `fix/sm-admin-key-use-live-monitor-key`  conclusion: `success`
- created `2026-12-10T18:36:16Z`, job `guard` green

## Cited log (verbatim, timestamped)

```
2026-12-10T18:36:56.8519395Z Ran 29 tests in 0.121s
2026-12-10T18:36:56.8519548Z 
2026-12-10T18:36:56.8519645Z OK
2026-12-10T18:36:56.8519995Z OK: no bare `git add -A` / `git commit -a` in workflows or scripts.
2026-12-10T18:36:56.9397173Z OK: no bare `git add -A` / `git commit -a` in workflows or scripts.
```

## What the conclusion says vs what the log shows

The badge says success; the log shows the tests actually ran (`Ran 29 tests ... OK`) and the scan
exited with the explicit clean line, so this is real work and not a green no-op. The `FAIL` block and
`1 violation(s).` 20 ms earlier belong to the unit test's synthetic `.github/workflows/bad.yml`
fixture (`test_bare_add_all_is_flagged`); the same step prints `OK` above it and the real-tree scan
in step 5 is the one that carries the verdict.

## What the next run must show

The same `OK: no bare ...` terminal line. If `Ran N tests` disappears, the unit layer was skipped.
