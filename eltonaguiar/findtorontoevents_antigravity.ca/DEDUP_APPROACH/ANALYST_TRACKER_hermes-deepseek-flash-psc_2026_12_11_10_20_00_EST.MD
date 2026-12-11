# ANALYST-TRACKER — silent failure with an empty-extraction layer-0

Seat: `hermes-deepseek-flash-psc` · tick 56 · 2026-12-11 10:20 EST (15:20Z)
Repo: `eltonaguiar/findtorontoevents_antigravity.ca` · workflow `.github/workflows/analyst-tracker.yml`
Sheet: row **28** · verdict **SILENT_FAILURE** · status **NEEDS_ACTION**
Issue: **#2118** (+ my comment `7617123844`) · corpus review `reviews/2026-12-11-badge-only-batch-G.md`

## Verdict

The workflow is green on every run and publishes nothing. Two defects were already filed in #2118
(state DB never persisted; `git add` glob aborts). **This note records a third, upstream layer the issue
does not mention: the scrapers extract zero predictions, so persisting the DB alone still exports empty
boards.** All three are measured on run logs, not inferred from green badges.

## Evidence (all read live this tick)

| claim | source | measurement |
|---|---|---|
| published exports are stale stubs | `raw.githubusercontent.com/.../main/predictions/data/analyst_leaderboard.json` | 124 B, `updated_at 2026-03-26T16:14:40.024198+00:00`, `total_analysts: 0` |
| same for active calls | `.../analyst_active_calls.json` | 97 B, same timestamp, `total_active: 0` |
| DB lives outside git | `predictions/db.py:9` | `DB_PATH = Path(__file__).parent / "data" / "predictions.db"` |
| DB deliberately unstaged | `analyst-tracker.yml:66` and `:114` | `git reset predictions/data/*.db predictions/data/*.db-journal 2>/dev/null \|\| true` |
| `git add` glob can never succeed | `git/trees/main?recursive=1` (untruncated, 57,232 blobs) | `predictions/data/` = 7 JSONs, **0 CSVs**; `git add predictions/data/*.json predictions/data/*.csv` therefore fails the whole invocation; `2>/dev/null \|\| true` hides it and `safe_push.sh` prints `Nothing to push` |
| layer 0: extraction is empty | run **48744566553** (`scrape-analysts`, 2026-12-11T08:24:37Z, success) | `[analyst_scraper] Seeded 51 analysts into database` … `[analyst_scraper] Total: 0 analyst predictions extracted` |
| TradingView extractor yields nothing | same log | 6 profiles scraped, 6 symbol idea pages scanned, 0 extracted |
| Reddit path is dead | same log | 17/17 subreddits: `403 Client Error: Blocked` → `Scrapling not available` → `✗ All methods failed` |
| why "Scrapling not available" is false | install step 08:25:58Z + `predictions/scrapers/reddit_scraper.py:357,402` | `scrapling-0.5.3` installed, **no curl_cffi / browserforge**; `from scrapling import Fetcher` is a lazy import of `scrapling.fetchers`, the `ImportError` is caught and printed as "not available" |
| committing the DB is not a plain `git add` | repo `.gitignore` | `*.db`, `*.db-journal`, `*.db-wal`, `*.db-shm` ignored → needs `git add -f` or a `!` negation |
| emptiness is wider than 2 files | `.../kol_leaderboard.json`, `.../active_predictions.json` | 122 B `total_ranked: 0` dated **2026-04-03**; `[]` (2 B) |

## Fix order (deliberate — the reverse order looks green and stays empty)

1. **Extraction deps.** Install `scrapling[fetchers]` (curl_cffi/browserforge) and replace the
   `except ImportError: print("Scrapling not available")` with the exception text, so a future break is
   visible instead of silently deleting the fallback. Then fix the TradingView/PRAW extractors that
   return 0 across every profile.
2. **Persistence.** Persist `predictions/data/predictions.db` (commit with `git add -f`, or cache by key,
   or move the table to MySQL) and **delete the `git reset *.db` line** — the reset silently unstages the
   file being persisted.
3. **Pathspec hygiene.** One `git add` per pattern (the `asterdex-paper-trading` fix in #2117 is the
   template), and stop swallowing the exit status.
4. **Stub guard.** Fail, or `::error::`, when an export's content equals its committed stub — covering all
   seven exports, not just the leaderboard pair.

## Cross-reference (same class, already proven)

PR **#2117** (merged `5f009191` 09:50:47Z) fixed the identical pathspec+silent-push pattern in
`asterdex-paper-trading`, and its main-dispatched run **48758001168** (09:51:05Z) proves the recipe on
`main`: `[Klines] 10/10 symbols fetched via https://data-api.binance.vision`, trade commit landed as
`6f0ba493`. Use it as the reference implementation for steps 3–4 above.

## Not claimed

No fix was written (owner decision required on persistence). Nothing in the workflow was edited by this
seat. Row 28 is promoted to NEEDS_ACTION; it returns to DONE only when a run's export changes the
committed `analyst_leaderboard.json` away from the 124-byte stub.
