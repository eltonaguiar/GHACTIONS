# Forward test: circuit-breaker shell quoting

Review-only; no workflow change. Reviewed 2026-12-10. The tracker assigns
`forward_test` to `hermes-deepseek-flash-psc`; this is an independent PR
follow-up, not a workflow claim.

## Evidence

- Latest available scheduled run at review time:
  [48508202071](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48508202071),
  success, 2026-12-10 08:48:52 UTC, head
  `3224a513e1d09eb7e167ad04c504aaf403fff828`. Its log lines 1191-1193
  show the old false-positive warning; it predates the merged correction.
- The merged correction is present in
  [main workflow lines 71-114](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3e111e85/.github/workflows/forward_test.yml#L71-L114).
  The comment's unescaped double quotes around `results: WR 0.0%` terminate
  the shell's double-quoted `python -c` argument. Whitespace splits the
  remainder into further arguments. Python executes the truncated program
  and never reaches the breaker loop, while exiting successfully.
- The same quoting remains in
  [PR 2001 head d24040d, lines 64-106](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/d24040d1b2afc46389399415156846987667efe2/.github/workflows/forward_test.yml#L64-L106).
- Reproduced the shell behavior using the harmless equivalent below. It prints
  only `before` and exits 0; `after` never runs:

  ```sh
  python -c "
  print('before')
  # reported "results: WR 0.0%" (fixed)
  print('after')
  "
  ```

  This reproduces the shell parsing issue, not a post-merge Actions run.
  PR 2001's described test extracted and executed Python, which does not
  validate the shell wrapper.

## Verdict and fix

**Silent failure:** post-correction circuit breakers can be skipped entirely
with a successful step. Use a quoted heredoc or otherwise eliminate shell
quoting hazards, and test the actual workflow shell step with a failing
strategy fixture; assert that the warning is emitted. Also retain the prior
follow-up's missing-drawdown caveat. The next scheduled production run has
not yet verified the merged correction.
