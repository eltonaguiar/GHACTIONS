# badge-only batch T183 — 2026-12-14T15:55Z (2026-12-14 10:55 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146
rows in `data/workflows.json`), starting at `hoffman-tracker` (cursor left by batch T182). Next cursor after
this batch: `kalshi-snapshot`.

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none
borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.
No `##[error]` or `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **hoffman-tracker** | 49286304043 | 2026-12-14T12:28:39Z | **GREEN_VERIFIED** | `2026-12-14T12:29:08.6118326Z Hoffman IRB Strategy Tracker — 2026-12-14T12:29:07.891315Z` |
| **honest-kill-switch** | 49291070925 | 2026-12-14T12:55:16Z | **GREEN_VERIFIED** | `2026-12-14T12:56:04.1622810Z   Total strategies:       225` |
| **hypothesis-registry-guard** | 49173703930 | 2026-12-13T22:38:40Z | **GREEN_VERIFIED** | `2026-12-13T22:39:20.2448338Z append-only: 234 registered id(s) before, 235 after, none removed - OK` |
| **hyro-bridge-regen** | 49220840743 | 2026-12-14T05:37:44Z | **GREEN_VERIFIED** | `2026-12-14T05:39:27.1152164Z POST: 15 symbols, generated_at=2026-12-14T05:39:26.985101+00:00` |
| **incidents-enhancements-nightly** | 49215803699 | 2026-12-14T04:56:45Z | **GREEN_VERIFIED** | `2026-12-14T04:58:28.3549116Z 19 uploaded, 0 failed, 4 skipped (local missing)` |
| **incubator-pipeline** | 49233012674 | 2026-12-14T07:10:43Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T07:16:00.6267717Z   Found 0 seed strategies` |
| **incubator-strategies** | 49307984072 | 2026-12-14T14:22:19Z | **GREEN_VERIFIED** | `2026-12-14T14:23:08.5955014Z Incubator Strategies v1.0 -- 5 strategies` |
| **insider-trades-refresh** | 49283322008 | 2026-12-14T12:12:04Z | **GREEN_VERIFIED** | `2026-12-14T12:18:34.8863576Z 2026-12-14 12:18:34 [refresh_insider_trades] INFO: Done | tickers ok=119 fail=34 | rows upserted=1691 | open-market BUYS (P)=26` |

## The finding — incubator-pipeline STEP 1 extracts 0 seed strategies on every run (issue #2302)

Run 49233012674 (schedule, success, 2026-12-14T07:10:43Z) prints `[seed_extractor] WARNING: .../alpha_engine/data/alpha.db not found, returning empty`,
`Found 0 seed strategies`, `Seeds: 0 | Permutations: 4987 | Backtests: 24935`. Same in 49079242271, 48732713782, 48491941320.
`alpha_engine/incubator/seed_extractor.py:22` reads only `alpha_engine/data/alpha.db`; `.gitignore` carries `*.db` and `**/*.db`, so no CI
checkout ever has it, and `git grep alpha.db` over `.github/workflows` returns nothing. The docstring (line 4) claims a MySQL audit-DB
query; `mysql` appears nowhere else in the 227-line file. `run_incubator.py:71-78` and `:90-96` use seeds only when `len(seeds) > 0`,
so seed archetype mapping and `seed_strategy` tagging never run; `archetype_boost` (lines 73-77) is built and never passed to
`generate_permutations()` (lines 82-86). The pipeline still ranks 4679 candidates, saves 35, exports 20 paper-ready, commits 964d2476,
pushes and deploys 3 files — the defect is that the graduation-from-real-performance path is dead, not that output is missing.

## Per-row notes

- **hoffman-tracker** (49286304043, schedule): Report-only tracker (no DB write, no commit). 3 open irb_hoffman positions (BNBUSDT, XRPUSDT, ADAUSDT); prints 'No closed trades yet — strategies are collecting data'. No DISCORD_WEBHOOK_HOFFMAN set so no alert delivery — informational only. No error/traceback in log.
- **honest-kill-switch** (49291070925, schedule): 225 strategies evaluated against kill gates, 54 killed, commit ca417f59 (2 files, 116+/116-), push attempt 1 OK. Write path now fails loudly on 3 failed pushes (workflow exits 1).
- **hypothesis-registry-guard** (49173703930, push): Push-only workflow (category main, 0 crons, no schedule runs; resolved from its own runs endpoint, latest push run on main, branch main). ID tests 4 passed, append-only check 234->235 OK, append-only tests 5 passed.
- **hyro-bridge-regen** (49220840743, schedule): 15 symbols resolved, writer exit 0, bridge regenerated 15/15, commit 9ce81d3f pushed to main. The two push-run failures (48284593853, 48284343482, 48284893294) are on branch fix/forward-trackers-20261209, not main.
- **incidents-enhancements-nightly** (49215803699, schedule): Two upload phases both 0 failed (12 and 19 files); 4 skipped are explicit 'local missing — not built on this runner' manifest entries (claudes_test_dashboard.json, regime_report.json x2 hosts), which is the manifest working, not failure.
- **incubator-pipeline** (49233012674, schedule): Output real (4679 candidates ranked, 35 saved, 20 paper-ready exported, commit 964d2476 pushed, 3 files deployed). STEP 1 is a permanent no-op in CI: the only source extract_seeds reads is alpha_engine/data/alpha.db, which .gitignore excludes (*.db, **/*.db); the docstring's MySQL audit-DB fallback has no code (seed_extractor.py:4 is the only mention of mysql). Issue #2302 filed. Row stays GREEN_VERIFIED in INDEX pending that issue.
- **incubator-strategies** (49307984072, schedule): 5 incubator strategies evaluated, 3 picks written to alpha_engine/data/incubator_picks.json, commit 521ab1c0 (14+/48-), push attempt 1 OK.
- **insider-trades-refresh** (49283322008, schedule): 119/153 tickers fetched, 1691 rows upserted, 26 open-market buys. The 34 fails are all ETFs/index ETFs (QQQ, VOO, VTI, TLT, ...) logged as 'no CIK' — expected, ETFs have no SEC insider filings. SM_ADMIN_KEY unset warning is generic boilerplate; the run upserts via DB_* secrets, not admin endpoints.

## Not done

- No code PR (the incubator-pipeline fix is a design choice — JSON seed snapshot, MySQL query, or loud failure — laid out in #2302).
- No merges; PRs #2284 and #2278 untouched. Other open issues untouched.
- `data/*.json` (generator-owned) and the tracker sheet not edited.

