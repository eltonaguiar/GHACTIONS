# Final accounting — all 18 failures, zero unknowns

Date: 2026-12-22 · seat: desktop-081g9oh/repo/omp-gha-offload
Supersedes the "NOT RESOLVED" line about `fetch-movies-v3` in `2026-12-21-runner-census.md`.

## `fetch-movies-v3` is resolved — and my earlier report was my own error

Run 50766971098, job `refresh`, step #5 `Refresh and verify both database hosts`:

```
##[error]error: Path 'gha_logs/2026-12-21/50754181869.no_logs.json' not uptodate; will not remove from working tree.
##[error]error: Path 'gha_logs/2026-12-21/50754558220.no_logs.json' not uptodate; will not remove from working tree.
```

Identical to `db-sync-to-mirror` and `forex-smart-picks`. I had called it unresolved because my own
grep excluded the line as action-download noise. The data was there; the filter was wrong.

## Where the 18 actually land

| class | n | workflows | repo-side defect? |
|---|---|---|---|
| **reused-workspace** | 6 | `db-sync-to-mirror`, `forex-smart-picks`, `fetch-movies-v3`, `clean-ledger-v2-rebuild`, `buy-now-analysis`, `traditional-test-portfolios` | **YES — one defect** |
| guard firing correctly | 3 | `schema-drift-audit`, `auto-shutdown-monitor`, `mysql-stale-picks-resolver` | no |
| upstream / external | 4 | `scrape-events` (429/403), `goldmine-tracker` (timeout/blocked), `genome-price-integrity-guard` (Binance 451), `torontoevent-spike-scanner` (challenge) | no |
| missing secret or tool | 2 | `db-backup-email` (empty password), `quant-auditor-deep-nightly` (image dropped CLI) | no |
| real statistical result | 1 | `weekly_score_quartile_spread` — `|spearman| 0.09854 < 0.10000` | no |
| deprioritised by owner | 1 | `sports-clv-closing-capture` | no |
| already fixed and verified | 2 | `ops-db-egress-probe-hosted`, `claude-gainer-ml-live` | done |

Only **one** of the seven classes is a repo-side defect at all, and it is a single mechanism.

## The four wordings of that one defect

| symptom | reads as |
|---|---|
| `Path '…' not uptodate; will not remove from working tree` | a git error |
| doubled `PYTHONPATH` → present script "not found" | a missing file |
| `No such file or directory` for a directory in git | a missing directory |
| `Error while finding module specification` for a 46 KB module | a missing module |

A per-workflow bug hunt keeps finding "unrelated" defects. Check the workspace first.

## What is code, and what is a decision

**Code (one fix):** PR #2545 makes `.github/actions/recover-workspace` safe to run before
`actions/checkout`, which is the only ordering that repairs the failure. #2541/#2543/#2544 are
inline copies for three files; 44 of 49 self-hosted workflows have no protection and get it from
the migration #2545 unblocks.

**Decisions, not patches:**

- `schema-drift-audit` — regenerate the baseline (intentional drift) or fix the migration
- `db-backup-email` — set the missing DB password
- `genome-price-integrity-guard` — Binance HTTP 451 is a geo-block; needs a different provider region
- `weekly_score_quartile_spread` — `0.09854` vs a `0.10000` floor is a real result; accept or revisit the floor
- the three guards are doing exactly what they were written to do; silencing them would be the bug