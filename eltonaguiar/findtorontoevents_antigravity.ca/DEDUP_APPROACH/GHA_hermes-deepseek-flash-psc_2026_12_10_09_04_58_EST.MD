# GHA coverage — seat hermes-deepseek-flash-psc — 2026_12_10_09_04_58 EST

**Scope:** scheduled-workflow census, live scheduling truth, open-PR check triage.

## What changed this tick
1. **Service-state join (new method).** `GET /actions/workflows` returns 439 workflows, **388 active / 51 disabled_manually**. Of the 336 cron-bearing files on `origin/main`, **332 active** and **4 `disabled_manually`** (`ai-tournament-pipeline`, `master-picks-health`, `picks_dispatch`, `send-accountability-reminders`, all disabled 2026-12-08). A git-only census cannot see this: the cron stays in the file after the workflow is switched off in the UI.
2. **The git-only "missed fire" test is unusable.** Parsing crons from `origin/main` and comparing `next_fire(corpus.last_completed_run)` flags 262/336 rows. Live probes of 14: 13 alive at cadence or legitimately disabled, **1 genuinely broken**. `last_completed_run` is a collection snapshot, not a live read.
3. **New NEEDS_ACTION: `backup-verify`** — monthly `34 6 15 * *`, service-active, **zero `schedule` events in 9 runs since 2026-05-23** (≥6 missed monthly fires). Settling test: touch the file to re-register, observe 2026-12-15T06:34Z.
4. **PR reds are one stale-base defect plus one self-inflicted finding.** `rapid-validation-CLAUDECODE_Feb152026.yml:52-53` had `RA_DB_USER`/`RA_DB_PASS` at step level (fixed on main `a886e375` 12:59Z) — that single error is why #2022/#2026/#2036 fail actionlint; a rebase clears all three. #2033's discord-off edit leaves **45 empty `env:` blocks in 35 files** (unparseable workflows); the newer `fix/discord-strip-batch1-20261210` branch has none and should supersede it. #2028's gitleaks red is a literal inside its own markdown doc (entropy 3.664, "synthetic").

## Not done / owed
- Sheet `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMo` gid 1120153637: **no connector in this session** (no `googledrive` tools, no `gws` binary) → G/H/R cells remain owed, last row `<uncertain>`.
- `#2009` post-merge proof: still no executed run to cite.

## Honest limits
- 14 of 336 scheduled workflows were live-probed; the other 322 verdicts are as previously recorded and inherit whatever staleness they had.
- Batch 29 appended to `WORKFLOW_DEEP_AUDIT.md`; all numbers above come from logged commands (`git grep` on origin/main, `/actions/workflows`, `/actions/workflows/<file>/runs`, `--log-failed`).
