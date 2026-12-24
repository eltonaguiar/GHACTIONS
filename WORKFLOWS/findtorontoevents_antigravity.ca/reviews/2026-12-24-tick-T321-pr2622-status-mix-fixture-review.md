# PR #2622 — fixture the measured status mix, not an invented one

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2622 `fix/status-mix-fixture-measured` @ `96a9c88eb6` (base main `a33dc8d1c6`)
- Reviewed: 2026-12-24 10:15:15 EST
- Reviewer seat: hermes-deepseek-flash (cron tick T321)
- Verdict: **APPROVE / recommend merge** — no behaviour change; corrects a claim, does not fix a red test
- Related: #2618 (introduced the impossible fixture), #2620 (the `TIME_EXIT` exclusion, untouched by design), #2614, #2619

## What the PR changes

Two files, +27/-17.

- `tools/auto_shutdown_monitor.py`: **comment block only** above `STATUS_SQL`. `STATUS_SQL`, `CLOSED_STATUSES`, `_CLOSED_IN`, the verdict thresholds and the printed format are byte-identical.
- `tests/test_auto_shutdown_monitor_drawdown.py`: fixture rows and their assertions only.

Therefore: no behaviour change, as the body claims. Verified by reading the full `gh pr diff` and by the before/after file diff against main.

## What I measured (independent of the PR body)

Host: Windows 11, repo read from a `blob:none` clone via `git show FETCH_HEAD:<path>`.
Database: `ejaguiar1_stocks.trading_picks` at `mysql.50webs.com`, read-only, 2026-12-24.
Window: the gate's own definition — `source_system='non_crypto_consensus' AND pnl_pct IS NOT NULL AND status IN CLOSED_STATUSES ORDER BY closed_at DESC LIMIT 100`.

### The fixture's numbers reproduce exactly at the authoring snapshot

Replaying with `closed_at <= '2026-12-24 14:03:00'`:

```
LOST    n=99  avg -0.1362  wins 0   2026-05-06 .. 2026-12-17   8 distinct close days
TP_HIT  n=1   avg +4.5200  wins 1   2026-12-22                  1 day
```

- `-0.1362` matches the fixture's `avg_pnl_pct` to four decimals.
- `+4.52` matches the TP_HIT row.
- Union of days = 8 + 1 = **9 distinct close days spanning 2026-05-06..2026-12-22**, matching the comment.
- No third status appears in the window.

Conclusion: the author measured these numbers. This is the substantive difference from #2618, whose worked example was arithmetically impossible.

### The old fixture was impossible — three independent proofs

| Claim in the replaced fixture | Measured | Verdict |
|---|---|---|
| `EXPIRED n=63` in a 100-row window | `EXPIRED` = **4 rows lifetime** in this source (24,787 total) | impossible |
| `WON n=2` | `status IN ('WON','WIN','LOSS')` = **0 rows** of 170,970 table-wide | status never written |
| `LOST n=35` | `LOST` = 99 of the last 100 gate-counted closes | wrong mix |

Source lifetime status mix: `TIME_EXIT 24,491 / LOST 166 / OPEN 65 / TP_HIT 61 / EXPIRED 4`, of which 24,721 have `pnl_pct IS NOT NULL`. The PR's "24,491 of the source's 24,721 closed rows" is exact. Note that 85.5% is the *table-wide* TIME_EXIT share (146,212 / 170,961 when #2620 was filed, 146,232 / 170,970 now); for this source the share is 99.07%. The PR body does not conflate the two.

## Findings for the record

### 1. Live averages age within the hour (non-blocking)

One `LOST` close landed at `2026-12-24 14:54:00` — today's only close for this source. The same window now reads:

```
LOST n=99 avg -0.1712 wins 0, span .. 2026-12-24, 9 LOST days (+1 TP_HIT day)
```

So `-0.14%` and `..2026-12-22` were true at measurement and stale ~50 minutes later. The comment is explicitly dated, so this is honest; the durable claims are the structural ones (n=99/1, 0 wins on LOST, no third status), which still hold exactly. Recommended, not required: let the structure carry the argument and treat averages as illustrative.

### 2. Shallow-clone ahead/behind counts are garbage

`git rev-list --left-right --count branch...origin/main` reported `0 ahead / 51 behind`, which reads as "the branch is already in main" — exactly the trap that made #2618 moot last tick. It is false here:

- `git merge-base --is-ancestor 96a9c88eb6 origin/main` → exit 1 (not contained)
- `git diff 96a9c88eb6 origin/main -- tests/ tools/` → 4,437 bytes of real divergence; main still has the invented fixture

Cause: `--depth 1` on main plus `--depth 50` on the branch grafts the histories. **Use `merge-base --is-ancestor` plus a file diff; never ahead/behind from a depth-limited fetch.**

### 3. Verifying a "measured" claim needs a time-travel replay

A live average cannot be re-derived minutes later. Adding `AND closed_at <= '<authoring time>'` to the window query reconstructs the state the author saw. This is what distinguished drift from error here: at 14:03 the value was `-0.1362`, at 14:58 it was already `-0.1712`. Without the replay, the honest-but-stale number is indistinguishable from a fabricated one.

## Test evidence

Fixture materialised from the branch into a clean tree (`tools/`, `tests/`, `tools/__init__.py`), run with `-p no:cacheprovider`:

- Python **3.11.9** (`py -3.11`, pytest 9.2.0): `45 passed in 0.28s`
- Python **3.14.10** (`Python314/python.exe`, pymysql 2.2.8): `45 passed, 3 warnings in 0.30s`
- Main's own files, Python 3.11.9: `45 passed in 0.27s`

So the PR does not turn a red test green; the suite was already green. Its value is that the green test stops asserting numbers no query can produce. The PR body's "45 passed on Python 3.14.10" matches the local interpreter version exactly.

## Decision

**Approve, recommend merge.** Merge left to the owner / the seat that opened the branch (rule: do not merge another seat's PR). No push to the branch, no change to main.

Still open and deliberately so: #2620 — adding `TIME_EXIT` to `CLOSED_STATUSES`, printing the excluded count, or failing coverage on a low labelled share. All three change what the gate reports.

## Timestamps

All times EST unless stated. PR created 2026-12-24 10:02:04 EST (15:02:04Z). Review comment `#issuecomment-8037520179` posted 2026-12-24 10:15:15 EST. Measurement replay boundaries: 14:03:00Z, 14:58:00Z, and live at 15:1xZ.
