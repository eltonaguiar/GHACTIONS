# Badge batch 4 - quant-auditor-deep-nightly - 2026-12-31

- **Verdict:** SILENT_FAILURE
- **Run:** 52918366086 (newest on main; conclusion success, created 2026-12-31T06:47:09Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow quant-auditor-deep-nightly.yml --branch main`; log read with `gh run view 52918366086 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
##[warning]installed claude CLI has no 'code' subcommand (it cannot run 'claude code agent ... --input ...') - deep audit skipped this run
```

## Mechanism

The npm-installed claude CLI no longer exposes a `code` subcommand, so the deep audit never executes and only a `::warning::` is emitted while the job stays green. The same warning is the terminal line in the two previous nightly runs (52697343643, 52467060931) - 3 consecutive nights skipped.

## Next run must show

Evidence that the deep audit actually ran (a claude code agent transcript or a fresh audit JSON with today's timestamp), not the skip warning.
