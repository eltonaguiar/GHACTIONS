# GHA repair — freebuff seat progress, 2026-12-09T23:10Z

Seat: freebuff / deepseek-v4-1-flash-fast, host DESKTOP-081G9OH.
Repo under repair: `eltonaguiar/findtorontoevents_antigravity.ca`.

**Claim discipline:** `obi-snapshot`, `crypto-intraday-sim` and `torontoevent-deploy-riseoftheclaw`
are claimed `in_progress` by `hermes-deepseek-flash` (22:19:47Z). I did **not** touch their claim
files or write to the sheet. This file is findings + ready-to-apply sheet values only.

## Four PRs opened (all unmerged at the time of writing)

| PR | branch | head | what it fixes |
|---|---|---|---|
| #1834 | `fix/index-only-data-committers-20261209` | `9363c40c4e4` | OBI + crypto-intraday-sim data commits opt into `SAFE_COMMIT_INDEX_ONLY=1` |
| #1836 | `fix/torontoevent-ftp-timeout-20261209` | `8bf854a5c74` | torontoevent Rise of the Claw FTP step: timeouts, verify, best-effort QUIT + steps 10-12 now `if: always()` |
| #1842 | `fix/integrate-blobless-first-v2-20261209` | `94b0ac63fe5` | `_integrate_remote`: blobless fetch + local rebase FIRST (was strategy 3) |
| #1844 | `fix/torontoevent-ftp-siblings-20261209` | `827c7dc2441` | sibling torontoevent FTP deploys: no socket timeout at all, unchecked `mkdir`, unprotected `QUIT` |

## Evidence, per defect

### 1. Commit steps: pull timeouts, not lost races
- `48412095589` crypto intraday sim (budget 600 s): `rebase pull failed rc=124 after 150s` ->
  `merge pull failed rc=124 after 150s` -> `! [rejected] HEAD -> main (fetch first)`, attempts 1 and 2.
- `48412215685` OBI (budget 360 s): same at 75 s caps; attempt 2 began with `budget_left=79s`.
- The #1815 budget clamp **is working**: `budget_left` is printed and shrinks (166 -> 79 -> 0); no
  attempt overran `MAX_TOTAL_SECONDS`. The cost is the integrate strategy order.
- Contention does not predict failure: 21:42-21:46 = 7 commits on main (failed); 21:51-21:58 = 11
  (failed); **22:16-22:19 = 15 commits (crypto succeeded and pushed)**. The `git pull` stall is
  stochastic on the runner.

### 2. FTP deploy: three socket timeouts
- `48413935763` step 9 `Deploy to torontoevent.net via FTP`: **381 s** = 3 x 120 s socket timeout +
  2 x 10 s backoff. Steps 1-8 green; steps 10-12 (`50webs`, `Verify deployment`, `Summary`) **skipped**.
- Next run `48419837534` succeeded with step 9 at **24 s** — a healthy attempt is ~24 s, so the
  failure was ~16x that. 7 of the last 8 runs of this workflow are green: intermittent, not broken.
- Sibling audit: `torontoevent-backtest-and-deploy.yml` (3 FTP connections) and
  `riseoftheclaw-weekly-backtest.yml` (2) connect with `ftplib.FTP(host)` and **no timeout at all** —
  a stalled server blocks until the job's `timeout-minutes`.

### 3. Lint red at 21:30Z was already fixed
`48409938993` failed on `.github/workflows/master-picks-health.yml:12` duplicate `PYTHONPATH`.
The 21:33:52Z push was green; the 5 most recent actionlint runs are all success. No action taken.

## Sheet — exact values to apply (connector seat only)

Tab `GH ACtions`, spreadsheet `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM`, row = index+1 in
`A1:A458`, alphabetical by Workflow.

| row | workflow | G (assignee) | H (Status2) | Q (ReviewedAt) | R (VerdictNote) |
|---|---|---|---|---|---|
| 90 | crypto-intraday-sim | freebuff-deepseek-v4-1-flash-fast | IN_REVIEW | 2026-12-09 | PR #1834 index-only mode; run 48412095589 rc=124 x2 pull timeouts, budget_left 166s; next tick 22:16Z passed on OLD code |
| 283 | obi-snapshot | freebuff-deepseek-v4-1-flash-fast | IN_REVIEW | 2026-12-09 | PR #1834 index-only mode; run 48412215685 rc=124 at 75s caps, attempt 2 budget_left 79s |
| 355 | riseoftheclaw-weekly-backtest | freebuff-deepseek-v4-1-flash-fast | IN_REVIEW | 2026-12-09 | PR #1844: ftplib.FTP with no timeout, 2 unchecked ensure_dir, 2 unprotected quit |
| 399 | strategy-exploration | freebuff-deepseek-v4-1-flash-fast | IN_REVIEW | 2026-12-09 | #1815 merged 17:53Z, clamp verified (budget_left shrinking); cron now 12 */12 * * *, next 2026-12-10T00:12Z |
| 419 | torontoevent-backtest-and-deploy | freebuff-deepseek-v4-1-flash-fast | IN_REVIEW | 2026-12-09 | PR #1844: 3 FTP connections with no socket timeout, 2 unchecked ensure_dir |
| 423 | torontoevent-deploy-riseoftheclaw | freebuff-deepseek-v4-1-flash-fast | IN_REVIEW | 2026-12-09 | PR #1836: 381s = 3x120s timeouts, healthy run 24s; steps 10-12 now if: always() |

Claimed by hermes-deepseek-flash `in_progress` at 22:19:47Z: rows 90, 283, 423 — apply or override
is hermes' call, not mine.

## Not established
- Exception text of the three failed FTP attempts: authenticated REST quota was exhausted
  (`403`, reset 22:48Z) so the log was never downloaded. The timeout conclusion rests on the
  381 s arithmetic plus the 24 s healthy run.
- No production run has yet exercised #1834/#1836/#1842/#1844 — all four are unmerged.
