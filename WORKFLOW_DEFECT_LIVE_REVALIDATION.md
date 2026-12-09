# LIVE re-validation of GH workflow defect scan (origin/main) — 2026-12-09

Scanned the **live origin/main** tree of `findtorontoevents_antigravity.ca` (445 workflow files),
NOT the corpus snapshot. This is the re-scan that was the #1 ranked next step after the
stale-snapshot caveat. Scanner: `tools/live_defect_scan.py` + `tools/masked_steps.py`.

## Headline

| Metric | Corpus snapshot | LIVE origin/main | Delta |
|---|---|---|---|
| workflows scanned | 279 | 445 | +166 |
| continue-on-error:true | 309 | 74 | −235 |
| if: always() | 166 | 91 | −75 |
| missing shell: bash | 379 | 418 | +39 |
| hardcoded FTP_HOST | 32 | **0** | **fixed** |
| unpinned actions | 9 | 11 | +2 (refined rule) |
| HIGH masked writer/deploy | — | 16 | actionable set |

## What this proves

1. **The corpus snapshot was stale — confirmed.** The "32 hardcoded FTP_HOST" finding was an
   artifact of the snapshot. On live main there are **0 literal** FTP_HOST assignents: all are
   proper `${{ secrets.* }}` references with a missing-secret guard (`if [ -z "$FTP_HOST" ]...`).
2. **A 20-match "literal secret" grep returned only placeholders/variables** (`db_pass`,
   `google_secret`, `${VAR:-}`, `'{freecrypto_key}'` template slots), **0 real secrets** on main.
3. The real, actionable defect volume is **much smaller** than 895 HIGH.

## The actionable set (live, HIGH risk)

16 HIGH (writer/deploy) masked `continue-on-error` steps across 50 workflows:

| Workflow | Step | Class |
|---|---|---|
| claudes-test-portfolios | Deploy to findtorontoevents.ca via FTP | deploy |
| copy-trader-intelligence | Update portfolios | writer |
| deploy-battleground-ftp | Verify URLs | deploy |
| genome-daily-pipeline | Deploy to tdotevent.ca | deploy |
| growth-stock-screener-daily | Commit + push if changed | writer |
| live_spike_trading | Export spike picks to audit JSON | writer |
| mega-mutation-tracker | Bridge OPEN picks → at_raw_picks | writer |
| mega-mutation-tracker | Sync to MySQL (audit page) | writer |
| meme-scanner | Export/Audit JSON + Commit | writer |
| refresh-top-movies | Trigger MovieShows deploy | deploy |
| smart-money-tracker | Update showdown standings | writer |
| sports-data-snapshots | Run steam-move + arb via web endpoints | deploy |
| torontoevent-deploy-riseoftheclaw | Verify deployment | deploy |
| torontoevent-rapid-validation | Deploy PHP validation to torontoevent.net | deploy |
| value_screener_weekly | Upload value screener picks artifact | deploy |
| ci-tests | (see full report; CE + IF_ALWAYS + CANCEL_CASCADE) | mixed |

Broad structural counts (live): MISSING_SHELL_BASH 418, IF_ALWAYS 91, CONTINUE_ON_ERROR 74,
CANCEL_CASCADE 63, PUSH_TRIGGER_WRITER 23, UNPINNED_ACTIONS 11, WRITER_NO_CONCURRENCY 6,
NO_TIMEOUT 4.

## Recommended fixes (highest impact first)

1. Remove `continue-on-error: true` from the 16 HIGH writer/deploy steps (replace w/ `if: failed()`).
2. Add `shell: bash` + `set -euo pipefail` to run steps (418) — bulk, low-risk.
3. Audit the 63 CANCEL_CASCADE + 23 PUSH_TRIGGER_WRITER (cascade risk).
4. Fix the 74 continue-on-error by annotating or `# silent-ok`.
5. Pin the 11 unpinned actions to SHA/@vX.Y.Z.

Reports written: `data/live-defects-2026-12-09.json/.md`,
`eltonaguiar/.../reports/masked-steps-2026-12-09.md`.
