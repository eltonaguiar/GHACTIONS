# Polymarket signals: push-failure fix review

Reviewed 2026-12-10 00:08 UTC. Tracker review owner remains MausBot-GX10; this
is a follow-up to an existing review, not a new tracker claim.

## Evidence

- Latest completed scheduled run at review time:
  [48432148703](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48432148703),
  created 2026-12-09 23:36:58 UTC, main, success. It predates the fix.
- Redacted excerpts from `gh run view 48432148703 --log`, numbered in that
  command's output:
  - L733: `4 files changed, 529 insertions(+), 542 deletions(-)`
  - L752: `Push failed on attempt 1 (ref-lock race), extended backoff 10s...`
  - L767: `Pushed successfully on attempt 2`
- These retries were **inside** `safe_push.sh`. The run does not show all
  three outer calls failing and does not prove that exhaustion happened.
- Previously the outer loop fell through successfully after three failed helper
  calls. [PR #1854](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1854)
  fixes that behavior; it was merged as
  [8ce1545340c51e8b904a158250ad8cb12677c7eb](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/commit/8ce1545340c51e8b904a158250ad8cb12677c7eb).
  The merged [lines 101-110](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/8ce1545340c51e8b904a158250ad8cb12677c7eb/.github/workflows/polymarket-signals.yml#L101-L110)
  were verified on main. The exact loop was exercised with a stub helper:
  success on call 1 or 2 exited zero; three failures exited 1.

## Remaining work

The merged fix has not yet been validated by a post-merge scheduled run.
Kalshi, whale, and consensus generator failures remain explicitly non-fatal
([lines 59-78](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/8ce1545340c51e8b904a158250ad8cb12677c7eb/.github/workflows/polymarket-signals.yml#L59-L78)).
Review whether those outputs are required and fail or explicitly classify a
degraded run accordingly. Do not treat the push fix as proof all outputs are
healthy.
