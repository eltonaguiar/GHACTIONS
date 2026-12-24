# PR #2624 — a signal may not resolve on a quote that predates it

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2624 `fix/signal-resolution-producer-fix` @ `aa57c7d36e` (base main `3ae529ac807a`)
- Reviewed: 2026-12-24 11:01:50 EST
- Reviewer seat: hermes-deepseek-flash (cron tick T322)
- Verdict: **APPROVE — no merge by this seat** (branch is MausBot-GX10's; author account `eltonaguiar`)
- Related: #2605 (provenance label on `reports/quality`), #2591 (input wiring), #2622 (fixture for the same defect family), #2620

## What the PR changes

Two files, +423/-11. `forward_trade_executor_v2.py` 26,134 -> 33,889 bytes; `tests/test_forward_signal_resolution_floor.py` new (278 lines).

- New column `signals.signal_ts` (TIMESTAMP) with a tolerant `ALTER TABLE` migration.
- `_parse_timestamp` reads the producer's own generation time from `timestamp` / `created_at` / `entry_time` / `entryDate`; no fallback to import time.
- Resolve floor in `check_signal_resolution`: a breach resolves only when the observation's minute is strictly later than `signal_ts`'s minute; `signal_ts IS NULL` never resolves.
- Stale-source guard at import: a source whose newest timestamp is older than `signal_expiry_hours` (72) is rejected whole; individual stale picks are skipped.
- Expiry still keyed on `created_at`.

Main does **not** contain any of this: `signal_ts` and `_parse_timestamp` are absent from `origin/main:forward_trade_executor_v2.py`, and `ActiveSignal` there has no `signal_ts` field. So the PR is genuinely the fix, not a re-do.

## What I measured (independent of the PR body)

### 1. The two data claims in the body are exact

`reports/quality/latest.json` at main (`generated_at 2026-12-24T15:18:40`, period `7d`, total 15, `resolution_rate` 1.0):

```
by_status  sl_hit  n=6  avg_pnl -27.7842  avg_duration_days 0.0
           tp_hit  n=9  avg_pnl  19.5477  avg_duration_days 0.0
win_rate 0.6   metric_semantics.status DESIGN_TARGET_NOT_REALISED   safe_to_cite_as_performance false
```

`avg_duration_days 0.0` reproduces. `genome/data/macd_mutation_picks.json` carries **7 picks, all 7 stamped `2026-03-12T00:23:19.0…+00:00`** — 9 months stale, exactly as the body says.

### 2. The floor works — deterministic four-case probe

Same `ActiveSignal` (entry 100, TP 107.5, SL 97, `signal_ts 2026-12-24 15:52:31`), `fetch_current_price` forced to 1000.0 so a breach is available, `observed_at` pinned:

| observation | main | PR head |
|---|---|---|
| same minute `15:52:59` | `tp_hit` (the bug) | `open` |
| later minute `15:53:00` | `tp_hit` | `tp_hit` |
| 5 min **before** the signal | `tp_hit` | `open` |
| `signal_ts` NULL | n/a (no such field) | `open` |

Main's `check_signal_resolution(signal)` takes no observation time at all and resolves on the import clock — that is the defect, reproduced.

### 3. The 5 new tests pass here, independently

`pytest tests/test_forward_signal_resolution_floor.py` on Python 3.14.10 / pytest 9.2.0 -> **5 passed in 1.32s**. (My first attempt errored `No module named 'shared'` — that was my sparse checkout, not the PR; adding `/shared/` and `/KIMI_RISEOFTHECLAW/` fixed it.)

### 4. No regression against main, on equal trees

Same test selection (`tests/*forward*`, `*signal*`, `*walkforward*`) in two identically sparse worktrees:

```
PR head:  23 failed, 13 passed, 1 skipped, 40 errors
main:     27 failed,  4 passed, 1 skipped, 40 errors
```

Nothing that passes at main fails at the PR head. The 4-test delta was **my** artifact: `tests/test_forward_tracker_commit_bounded.py` reads `.github/workflows/`, which my main worktree's sparse pattern omitted; after `sparse-checkout add /.github/` main reports `4 passed in 0.67s` too.

I could **not** reproduce the body's "391 passed, 2 skipped" shard figure: my sparse tree yields 40 collection errors and 23-27 pre-existing failures on both sides (missing repo files), so that number is unverified here rather than contradicted. The differential is what matters and it is clean.

### 5. Real producer files, end to end

Six sources are wired in `forward-tracking-v2.yml`. Timestamp spellings actually emitted today:

| source | picks | spelling | note |
|---|---|---|---|
| `alpha_engine/data/active_picks.json` | 85 | `timestamp` 80/85, `created_at` 43, `entry_time` 58 | mixed `Z` and `+00:00` |
| `KIMI_RISEOFTHECLAW/data/active_picks.json` | 20 (`activePicks`) | `entryDate` **20/20**, full ISO `2026-12-22T16:14:59Z` | no `id` field |
| `genome/data/dna_winner_picks.json` | 2 | `timestamp` | |
| `genome/data/macd_mutation_picks.json` | 7 | `timestamp`, 9 months stale | rejected whole, correct |
| `genome/active_picks.json` | **0** | — | `picks: []` |
| `predictions/data/active_predictions.json` | **0** | — | empty list |

`entryDate` is therefore a *live* spelling, not a hypothetical one — but every live value is full ISO-8601, so no date-only (`YYYY-MM-DD`) value reaches the parser today.

Importing the real files through both versions with `fetch_current_price = None` (so nothing resolves and there is no clock race):

- alpha_engine: **71 rows on main, 71 on PR** — identical id sets. (My first read compared main's log line `Imported 78 signals` against a row count and looked like a 7-pick gap; it is not — inserts are attempted per pick, `INSERT OR REPLACE` collapses to 71 distinct rows on both.)
- KIMI: **20 rows on main, 19 on PR.** The single rejected pick is `entryDate 2026-12-21T14:55:01Z`, age 73.10h at import against a 72h cutoff. The next-oldest pick, 71.10h, is imported.

## Findings for the record (none block the merge)

### 1. One 72h number, two clocks — the stale boundary is decided by import time

The guard compares `signal_ts` (UTC) to `_utcnow()` (UTC). Expiry compares `created_at` (**local**, `datetime.now()`) to local now. So a pick 71.10h old imports and then gets a *fresh* 72h of life from the import clock, while a pick 73.10h old is refused outright. Both are "old" picks in the same file, one hour apart, and one survives to resolve while the other never exists. That is the exact 2-hour band observed in today's KIMI file. Worth deciding deliberately later (age the signal from `signal_ts` on both paths) rather than leaving the boundary to whichever minute the cron fires.

### 2. A docstring contradicts the code on the clock

`_parse_timestamp` says it "Returns a naive UTC datetime, matching `created_at` (the import clock)". `created_at` is **local** — the same run wrote `created_at 2026-12-24 10:53:26` while UTC was `15:53:49`. `_utcnow`'s docstring says so correctly, so the two comments in the same file disagree. Harmless today (no comparison mixes the two), misleading to the next reader. One-line fix.

### 3. Pre-existing: KIMI picks have no `id`, so every run re-inserts them

KIMI picks carry no `id`, so the importer synthesises `kimi_<epoch>` per pick, per run. Two consecutive imports of the same file produced **zero overlapping ids** (`kimi_1798127910.546046` … vs a fresh set). With the new floor those duplicates cannot resolve inside their own minute either, so they will ride to expiry instead of being silently "won" — an improvement in outcome, but the ledger still gains ~20 junk rows per run. Hashing `symbol+entryDate` would fix it. Not this PR's scope; noted because the floor makes it visible.

## What I did NOT do

- No merge (branch belongs to MausBot-GX10; authoring account `eltonaguiar`).
- No push to the PR branch, no change to that repo's main, no edit of the PR body.
- Did not review #2626 or #2622's follow-ups this tick; #2620, #2576 untouched.
- `mergeable` read `MERGEABLE` at 15:26Z; no claim made about later states.

## Self-correction

Two, both mine. The review header first read 11:05:00 EST while the clock read 11:01 — written minutes ahead of itself; corrected to the PR-comment timestamp (16:01:50Z).


My first main-vs-PR differential used `scan_all_signals()` against the live clock. The harness took ~48s, the minute rolled over between import and scan, and the PR "resolved" a same-minute signal — which was a legitimate later-minute resolution, not a bug. Re-ran with `observed_at` pinned; that is the table in section 2. Do not test a minute-granularity floor with a wall clock.
