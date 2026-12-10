# DB Password Leak Guard review — 2026-12-10

Review only; no workflow fix is included.

## Latest run and evidence

- Workflow: `.github/workflows/db-password-leak-guard.yml`, active, pull request trigger.
- Run [48437918942](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48437918942), job [148781547926](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48437918942/job/148781547926): success, 2026-12-10 00:14:28 UTC; job ran 00:14:31–00:15:04 UTC. PR head `7c9d543db0da34815934cf511c018c5431f12776`.
- Selected log excerpt, line numbers from `gh run view 48437918942 --log` (the fetched concatenated log):
  - L264: scanned additions between base `8ce1545340c51e8b904a158250ad8cb12677c7eb` and the PR head.
  - L265: used nine credentials from `DB_PASSWORDS_JSON`.
  - L266: `OK - no new hardcoded DB password literals.`
- Checkout took about 28 seconds of the 33-second job; no cache is configured. This run establishes a clean-input scan, not that a matching addition is rejected.

## Verdict and action

The job performed its scan, but **a green clean-input run does not verify its blocking behavior**. The existing metadata's claim that blocking was verified is stronger than the cited clean scan. Add a controlled non-secret positive/negative fixture test, including fork/secret-unavailable behavior.

At workflow lines 67–76, invalid or unusable secret JSON silently falls back to a narrower suffix pattern, so other configured password formats may go undetected. Fail explicitly when a supplied secret is malformed; make the intentionally limited no-secret fallback visible in the check result and test it.

At lines 85–91, matched added lines are printed while the explicit redaction only removes the weak suffix. Values extracted from a JSON secret are not necessarily independently registered for Actions masking. Avoid printing matching content altogether (report file and line numbers only), or explicitly mask each derived value before any possible output. Do not copy matched lines into evidence.

The prior review is `REVIEW-EVIDENCE-2026-12-09.md`. This review updates the evidence rather than claiming a workflow change or a completed negative-path test.
