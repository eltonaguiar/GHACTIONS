# Badge batch 3 - sports-clv-closing-capture - 2026-12-31

- **Verdict:** RED (corrected from GREEN_VERIFIED)
- **Run:** 53003780042 (this workflow's OWN runs endpoint, newest on main; conclusion failure, schedule, created 2026-12-31T16:56:21Z, head 97147524)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow sports-clv-closing-capture.yml --branch main`; log read with `gh run view 53003780042 --log`; lines below asserted verbatim (ANSI-stripped).

## Cited runtime evidence (verbatim)

```log
[clv_capture] credit meter unavailable ((1045, "Access denied for user 'ejaguiar1_sportsbet'@'132.196.87.202' (using password: YES)")): refusing to spend un-metered credits (pass --ignore-meter for a probe).
##[error](1045, "Access denied for user 'ejaguiar1_sportsbet'@'132.196.87.202' (using password: YES)"); no odds credits were spent. Restore DB reachability, or pass --ignore-meter for a probe that is neither capped nor recorded.
##[error]Process completed with exit code 5.
```

## Mechanism

The every-10-min Pinnacle closing capture failed this run: the MySQL credit meter could not be read (1045 access denied for the sportsbet user from runner IP 132.196.87.202), so the job failed closed without spending Odds API credits. Exit code 5. The preceding 5 runs on main were also failures, so this is not a one-off. The recovery step then found no preserved artifact: `No files were found with the provided path: reports/sports_clv_preserved_last.json. No artifacts will be uploaded.` - the preserved-lines fallback did not actually produce a file, a second defect.

The last GREEN_VERIFIED review (run 52665972829, 2026-12-30) predates this regression. Same defect class as #1917 (rotating runner IPs vs MySQL host allowlist), not a secret leak.

## Next run must show

The credit meter readable (no 1045) or an explicit --ignore-meter probe, and a preserved-lines artifact when the DB is unreachable.
