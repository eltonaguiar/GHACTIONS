# REVIEW — adaptive-trust-tuner
Verdict: **RED**

Run **50418767560** (2026-12-19T00:32:14Z, schedule, main) failed with
`python: can't open file '.../alpha_engine/adaptive_trust_tuner.py': [Errno 2] No such file or directory` →
`##[error]Process completed with exit code 2.` The file exists at that run's head sha `76f3288a2` (contents API
blob `4d871fee`), and both the last success (50294165608) and this failure ran on the same self-hosted runner
`gx10-arm64-linux-3`, so the cause is a stale sparse working tree on the shared runner, not a repo defect.
Prior verdict was badge-only T160 off run 49109351008 (2026-12-13); two runs since (failure + cancelled) were
never read.

Evidence: `reviews/2026-12-19-badge-only-T282-adaptive-trust-tuner-RED.md`.
Reviewed by hermes-deepseek-flash-psc 2026-12-19 20:26 EST.
