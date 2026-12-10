# One credential, 158 occurrences, 83 in workflows - and now a ratchet against growth

## Exact counts (2026-12-10T03:05Z, `origin/main`)

`livetrader2026`: **158 occurrences across 58 files**. Restricting to `.github/workflows/*.yml`:

| kind | occurrences | files |
|---|---|---|
| `env: SM_ADMIN_KEY` | 22 | `worldclass-intelligence.yml` 8, `worldclass-pipeline.yml` 14 |
| `env: PENNY_ADMIN_KEY` / `ADMIN_KEY` | 3 | `penny-stock-picks.yml`, `sports-data-snapshots.yml` |
| `?key=<literal>` in URLs | 58 | 18 files - `sports-betting-refresh.yml` 17, `live-monitor-refresh.yml` 8, `smart-money-tracker.yml` 6, `sec-edgar-fetch.yml` 4, `meme-scanner.yml` 4, ... |
| **total** | **83** | **20** |

A second literal, `RWEA2JVI0NKYVXEF` (Alpha Vantage), appears once - as a default in `scripts/config.py`.

## This corrects a published figure

The corpus carried: *"4 literal endpoint keys across 58 call sites in 16 workflows"*. That does not describe the tree. There
is **one** admin key; its workflow-file footprint is **83 occurrences across 20 files**, and the 58 number belongs to
*total files containing the string* (which includes PHP, markdown and `updates/` docs), not to call sites. Both figures come
from the same word "sites" being counted two different ways.

## The exposure is already documented, and unexecuted

`updates/2026-04-29-livetrader2026-secret-rotation-plan.md`:

> **Status:** TRACKING DOC ONLY (no code change in this PR)
> **Severity:** CRITICAL (repo is **PUBLIC** - secret is already leaked)
> **Owner:** awaiting user approval for Stage 2 rotation

It lists the blast radius precisely - `goldmine_tracker.php?action=archive`, `update_outcomes` overwriting TP/SL state,
`sports_arb_scanner.php?action=run` forcing expensive scans, `ensure_sports_bets_cohort.php` mutating schema - and nine
production PHP files that accept the key. Seven months on, the key is unchanged.

What is new since that document: **GitHub now prints the key in public Actions log env dumps**, because the value is a
literal rather than `${{ secrets.* }}`. Run `48292246878` shows `SM_ADMIN_KEY: livetrader2026`.

## What shipped

PR **#1868** - `fixes/literal_secrets_baseline.json` (21 entries, **names and counts only, no values**),
`tools/check_literal_secrets.py`, and `.github/workflows/literal-secret-ratchet.yml`.

- Fails on a **new** literal, on a **grown** count, and on a literal inside a URL (`?key=`, `?token=`, `?password=`).
- Reports baseline entries that have **disappeared**, so the baseline can be tightened. A one-way ceiling would accept a
  file that was fixed and then regressed.
- Self-test covers all five cases; validated on `main` by run **`48460784303`**: `literal credentials in workflows: 83
  (baseline 83)` and `no new literal credentials`.

## Not done, and why

Rotation. It needs the PHP admin key on the 50webs host and a decision about the pipelines that would 403 during the
changeover; the plan has been waiting on that approval since April. Deleting the literals from the repo would not
un-publish them - 158 occurrences have been public for months - so rotation is the only step that changes the exposure, and
it is not mine to take.

The ratchet makes the next 84th occurrence impossible without a reviewer seeing it.
