# GHACTIONS — TODO set (live update 2026-12-09)

State: workflow defect scan solved live; HIGH masked-step fixes in flight; branch count reconciled to 180.

## In flight (I am executing)
- [x] 16 HIGH masked `continue-on-error` steps: REMOVE on core writer/deploy, `# silent-ok` annotate on optional/fetch
  - [x] claudes-test-portfolios (deploy FTP) REMOVE
  - [x] genome-daily-pipeline (deploy tdotevent) REMOVE
  - [x] growth-stock-screener-daily (commit+push) REMOVE
  - [x] meme-scanner (commit JSON export) REMOVE
  - [x] torontoevent-rapid-validation (deploy PHP) REMOVE
  - [x] mega-mutation-tracker bridge + MySQL sync (writer) REMOVE x2
  - [x] copy-trader-intelligence Step 4 (writer) REMOVE
  - [x] refresh-top-movies trigger deploy REMOVE
  - [x] live_spike_trading export (writer) REMOVE
  - [x] sports-data-snapshots curl fetch annotate
  - [x] smart-money-tracker standings annotate
  - [x] value_screener_weekly upload-artifact annotate
  - [x] deploy-battleground-ftp Verify URLs annotate
  - [x] torontoevent-deploy-riseoftheclaw Verify annotate
  - [x] Validate YAML syntax on all edited files (14/14 OK)
  - [x] Document fix in updates/ per repo AGENTS.md (2026-12-09-gha-masked-high-fixes.md)
  - [x] Commit ONLY own files (15) to clean branch fix/gha-masked-high-20261209 + PUSHED branch
  - [ ] Re-run masked_steps.py against new branch to confirm HIGH count collapse (optional; needs branch checkout)

## Done this round
- [x] Live re-scan of 445 workflows on origin/main (stale-snapshot caveat resolved)
- [x] FTP secret exposure = 0 literals on main (all secret-refs)
- [x] Build tools/live_defect_scan.py; fix UTF-8 + UNPINNED rule; fix masked_steps.py UTF-8
- [x] WORKFLOW_DEFECT_LIVE_REVALIDATION.md written
- [x] Branch count reconciliation: 180 (A=B=C=D=180) — NOT 307 (repo data disproves prior number)

## Monitor / dispatch (subagents)
- [x] Monitor background branch census completion (peer review corroborates 180) — done (both shells agree)
- [x] Bulk shell:bash + set -euo pipefail (418 workflows) — SHELL_BULK_PLAN.md + data/shell-bulk-2026-12-09.json done: 275 SAFE / 135 NEEDS_REVIEW / 11 NOT_NEEDED / 24 already-shell
- [x] Audit CANCEL_CASCADE (63) + PUSH_TRIGGER_WRITER (23) — CANCEL_CASCADE_AUDIT.md done: 91 total (7 HIGH), 23 total (2 HIGH); guard-bare-git-add in both HIGH lists
- [ ] ci-tests.yml mixed (CE + IF_ALWAYS + CANCEL_CASCADE) — manual review before touching

## Blockers / owner decisions
- [ ] Branch deletion: count reconciled (180). STILL need: owner sign-off on exclusion patterns
  (claude/fervent-knuth-*, rescue/*, preserve/*, backup/*, pr/*, large-history singles) + ref backup
  before any deletion. AGENTS.md: never delete branches without confirmation.
- [ ] Key rotation (FreeCrypto/Finnhub + 9 legacy DB passwords) — owner action
- [ ] discord-bot host — owner decision
- [ ] FREELLMAPI issue — HELD until 2026-12-12 re-measure

## COMS
- [~] Post live-revalidation + branch-reconciliation + HIGH-fix summary to notes/
