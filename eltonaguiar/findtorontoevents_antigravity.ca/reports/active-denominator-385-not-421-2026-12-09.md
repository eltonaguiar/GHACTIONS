# The active denominator is wrong: 385, not 421 — 2026-12-09 (wakeup 10)

Read from the API, paginated: `GET /repos/{owner}/{repo}/actions/workflows?per_page=100&page=N`.
`total_count` = **434**.

| state | count |
|---|---|
| **active** | **385** |
| **disabled_manually** | **49** |
| total | 434 |

The corpus page states **442 files / 421 active / 15 disabled**. Every one of those three numbers is
measurably wrong for the question an auditor actually asks, and the error is directional: it
**overstates the work by 36 workflows** and **understates the disabled set by 34**.

## Why the two counts differ — they are different meanings of "disabled"

- The corpus counts **filenames**: 15 files carry a `.disabled` / `.retired` / `.draft` suffix in the
  tree. That is *residue*: files that do not parse as workflows at all.
- GitHub's `disabled_manually` is a **state on a normal `.yml` file** — the workflow is in the tree,
  fully valid, and switched off in the Actions UI. It will never run until someone turns it back on.

So a workflow can be (a) a `.disabled` file, (b) a `.yml` file disabled in the UI, or (c) both. The
corpus only ever saw (a). That is why `deploy-movieshows-all.yml` reads as "active YAML on origin/main"
in the corpus while GitHub reports it `disabled_manually` — I confirmed the file is present on main and
the API says disabled.

## The 49 disabled, grouped — this is where the dead work is

| cluster | count | members |
|---|---|---|
| **movies** | 5 | `deploy-movies-status-oracle`, `deploy-movieshows-all`, `deploy-movieshows2`, `deploy-movieshows3-hotfix`, `fetch-movies` |
| **sports** | 5 | `sports-betting-refresh`, `sports-data-snapshots`, `sports-forensics-weekly`, `sports-prediction-market-sync`, `sports-smoke-and-e2e` |
| **discord** | 4 | `discord-bot`, `discord-heartbeat`, `discord-token-selftest`, `discord_status` |
| **ops-laptop** | 4 | `ops-laptop-ssh-setup`, `ops-laptop-ssh-tunnel`, `ops-laptop-wsl-addkey`, `ops-laptop-wsl-probe` |
| **competition/leaderboard** | 4 | `ai-tournament-pipeline`, `algorithm-competition-refresh`, `fast-stocks-competition`, `torontoevent-algorithm-refresh` (+`ai-leaderboard-refresh`) |
| **probes/tests** | 5 | `queue-probe-max`, `queue-probe-single`, `test-fast`, `mermaid-test-deploy`, `db-credentials-test` |
| **other** | 23 | backfills, command channels, one-off fixers (`fix-ghost-cards`, `mysql_dedup_fix`, `resolver-step5-6-backfill`, `won-pnl-contradiction-backfill`, …) |

**Consequence for the audit:** "review all active non-scheduled workflows" against 421 sends a reviewer
at 36 workflows that are already off. Against **385**, the work shrinks and the residue question becomes
answerable: those clusters are not "should we disable them?" — they are **already disabled**, so they
cost zero minutes and the only live question is whether each cluster was switched off deliberately.

Two clusters deserve an explicit answer rather than an assumption:
- **movies (5)** — the entire movie refresh/deploy stack is off. If the site is still expected to
  self-update, that is a broken product surface, not a tidy estate. If it was retired on purpose, the
  estate invariant test that protects "one daily movie schedule" is guarding something nobody runs.
- **sports (5)** — the earlier open question "are the 40 + 28 silent steps in `sports-betting-refresh`
  safe?" is now moot: it cannot run.

## Correction to my own wakeup-8 report
I wrote "`movies-database-refresh.yml` has 0 runs while an invariant test protects the daily movie
schedule". **`movies-database-refresh` is not a file** — it is the *concurrency group name* shared by
`deploy-movieshows-all.yml` and friends. My "0" came from this:

```python
json.loads(r.stdout).get("total_count") or 0     # a 404 body -> None -> 0
```

A 404 response parsed as JSON yields `{"message": "Not Found"}`, so `.get("total_count")` returned
`None` and `or 0` turned a **missing workflow** into a **workflow with zero runs**. Same failure mode as
reading a raw.githubusercontent 404 as "not landed". The fix in code: treat a missing `total_count` key
as `unknown`, never as `0`.
