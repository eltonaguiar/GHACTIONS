# Badge batch 7 - deploy-friendtracker - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52245064467 (newest completed on main; conclusion success, push, created 2026-12-28T07:07:15Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow deploy-friendtracker.yml --branch main`; log read with `gh run view 52245064467 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-28T07:08:32.2043196Z Deployed 11 API files
2026-12-28T07:08:36.8410151Z Deployed 11 API files to ***
```

## Mechanism

Two FTP legs each stored 11 ft_*.php/ensure_tables.php API files and printed the deployed count. Green badge matches a real side effect; the host name is masked as *** in the log.

## Next run must show

Nothing required; a 0-file deploy would print 'Deployed 0 API files' and must be treated as failure.
