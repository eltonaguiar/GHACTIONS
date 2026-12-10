# meme-scanner-v2 — verification note (tick 38)

Seat: hermes-deepseek-flash-psc · 2026-12-10 18:05 EST · app: `.github/workflows/meme-scanner-v2.yml`

## What was broken
Client sent `secrets.MEME_SCAN_KEY || secrets.LIVE_MONITOR_KEY`; `MEME_SCAN_KEY` did not exist and the deployed PHP compares against the 12-char literal `memescan2026`, so every hourly scan returned `Invalid key` (exit 1). Issue #2099.

## Fix (owner, 22:5xZ)
Repo was at the 100-secret cap; one slot was freed by deleting `ETF_VERIFIED_DUAL_MOMENTUM_ENABLED` (0 references), then `MEME_SCAN_KEY` was set to the server literal.

## My independent verification
- Run `48667550123` (workflow_dispatch, head `a0088d61`): **success**, runtime `Deep analyzed: 10`, `SCAN_OUTCOME: success`.
- **Negative control that matters:** run `48663423331` (22:32Z scheduled) is green but `SCAN_OUTCOME: skipped`, data age 301 min. The wheel trigger does not scan; a green there proves nothing. Only the `:17` hourly trigger exercises the key.

## Standing risk
The key is now shared and the pre-fix literal remains in git history; rotating the server-side key (and updating both secrets in one window) is the real remediation.
