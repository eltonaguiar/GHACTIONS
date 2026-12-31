# alpha-engine-daily-picks — PROVISIONAL_GREEN

**Run:** 52851343773 (schedule, 7717c63e, 2026-12-30T22:17:02Z, conclusion `success`)
**Evidence:** whole-run log zip, ANSI-stripped, 1,033 lines
**Verdict:** PROVISIONAL_GREEN held — the run really generates and deploys picks, but every pick is missing the proof-protocol fields, so the output is not money-ready.
**Cause:** the generator emits 19 picks without `pf/sharpe/n/wr/oos_pf`; the validator warns per pick (0-18) and then says the candidates are not money-ready. Warnings, not errors, so the deploy proceeds.
**Fix:** none yet.
**Re-verify:** the next run must show either proof keys present on each pick, or an explicit decision that daily picks are advisory-only. A green badge alone does not resolve this.

## Log evidence (verbatim)

```
Picks generated: 19
Deployed to: https://findtorontoevents.ca/findstocks/alpha/
##[warning]Pick 0 missing proof-protocol keys: ['pf', 'sharpe', 'n', 'wr', 'oos_pf']
##[warning]Proof-protocol metadata incomplete — candidates not money-ready
 Picks:     19 generated
```

19 picks were generated and the FTP deploy named the live URL; the 19 per-pick warnings are the defect. The `Picks:     19 generated` line is the workflow's own summary.

## Side effects observed

- [x] FTP deploy to https://findtorontoevents.ca/findstocks/alpha/ (named in the log)
- [x] 19 picks generated (concrete count)
- [ ] proof-protocol metadata

## Next run must show

`Picks generated: N` with no `missing proof-protocol keys` warnings, or a recorded decision to keep advisory picks.
