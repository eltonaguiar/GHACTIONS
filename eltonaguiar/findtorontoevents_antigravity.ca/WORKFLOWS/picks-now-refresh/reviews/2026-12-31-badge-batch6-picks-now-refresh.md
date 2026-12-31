# Badge batch 6 - picks-now-refresh - 2026-12-31

- **Verdict:** RED
- **Run:** 53017509364 (newest on main; conclusion failure, created 2026-12-31T18:31:23Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow picks-now-refresh.yml --branch main`; log read with `gh run view 53017509364 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31T18:33:27.3190089Z pymysql.err.OperationalError: (1045, "Access denied for user '***_stocks'@'74.249.21.64' (using password: YES)")
2026-12-31T18:39:25.3636030Z MySQL write failed after 3 attempts: (1045, "Access denied for user '***_stocks'@'74.249.21.64' (using password: YES)")
2026-12-31T18:39:25.5197781Z ##[error]Process completed with exit code 1.
```

## Mechanism

The three newest runs on main (53017509364, 52965445430, 52917441404) all failed: every MySQL write retried 3x with 1045, then "Save picks to MySQL tracking table" raised and the job exited 1. Rotating-runner-IP 1045 class (#1917), not a credential leak.

## Next run must show

A run whose MySQL writes authenticate (no 1045) and that ends exit 0.
