# 187 of 440 stored workflow YAMLs were stale — not 3 — and I made a cron-parsing error worth recording

**When:** 2026-12-10 ~11:50Z · **Method:** local git only (GitHub API quota was 0 all cycle)

## The drift

The published page says *"414 current / 3 stale / 40 with no file on main"*. Measured against `origin/main` with
`tools/refresh_workflow_yaml.py --check`:

```
stored workflow.yml: current 253 | stale 187 | no file on main 20
```

An independent raw-text comparison of my own found **110** stale of 446 and 27 with no live file, which is the same phenomenon
measured slightly differently (the tool compares git blob SHAs and covers the 14 rows my loop skipped). Either way the number is
**two orders of magnitude above the published 3**.

These are not whitespace differences. Sampled:

| workflow | stored copy | live main |
|---|---|---|
| `backup-verify` | `cancel-in-progress: true` | `cancel-in-progress: false` |
| `ab_analysis` | steps without ids | `id: zero_pnl`, `id: ab`, `id: corr` added |
| `alpha-gainer-capture` | `bash safe_push.sh && break` | `if bash safe_push.sh; then pushed=1; break; fi` |
| `audit-dashboard` | — | +32 lines: the "Report cost-gate index staleness" step added on 2026-12-10 |

So the corpus's *job code* layer — the one the page calls "Complete" — was describing code from before this week's fixes,
including fixes made in this session.

**Repaired:** `refresh_workflow_yaml.py --write` refreshed **187** copies and their `meta.evidence`; `--check` now reports
`current 440 | stale 0 | no file on main 20`.

## Why this mattered immediately: my own scan was reading snapshots

Last cycle's masking scan and this cycle's first pass both read `WORKFLOWS/<slug>/latest/workflow.yml`. Re-running the same scan
against **live main** changed the result:

| source | workflows whose upload line ends in `|| true` |
|---|---|---|
| stored snapshots | 3 (incl. `torontoevent-rapid-validation`, before the fix landed) |
| **live main** | **2** — `forward-observations-ingest` (an `apt-get install`), `sports-data-snapshots` (a listing + a prune loop) |

Both survivors are near-misses, so the class is genuinely clean on main — but I could only say that after re-measuring. A static
finding drawn from a snapshot must be re-checked against the live file before it is published.

## The cron-parsing error I made and corrected

My first frequency pass this cycle reported `crypto-winner-scan` at **101 runs/day**, contradicting the corpus's "cut to 4/day".
The live file explains it:

```yaml
schedule:
# - cron: '*/15 * * * *'      # commented out
- cron: '2 */6 * * *'          # 4/day
- cron: '2 3 * * 0'            # weekly
```

My regex matched **commented-out** crons. The corpus page's own note — *"measured… comments stripped"* — exists precisely for
this, and I ignored it. Corrected numbers, comments stripped:

| | value |
|---|---|
| expected runs/day, stored snapshots | **3,645** across **346** scheduled rows |
| page's figure | 3,619 across 346 (drift from the rows changed today) |
| busiest | `meme-scanner-v2` **56/day** live (snapshot said 176 — my earlier throttle landed; the snapshot had not caught up) |
| next | `realtime-challenge` 96/day, `signal-engine` 49/day, then a long tail at 48/day |

The throttle claim was right and the snapshot was wrong; my comment-blind parse then produced a third, wrong answer. Only the
live file with comments stripped gives 56.

## Rule added to the method

1. **Strip comments before parsing any YAML value.** A commented cron is not a schedule.
2. **Re-measure a static finding against the live file before publishing it.** The corpus stores snapshots; snapshots drift.
3. **Report the tool's number and your own number when they disagree**, and say why they differ, rather than picking the
   flattering one.

## API note

Core quota was **0** for this entire cycle (`403 rate limit exceeded` at the previous wakeup, not reset yet). Everything above was
produced with local git against an existing clone, plus the corpus's own tools. The two pending run-verifications
(`#1997` at the hourly `:57`, `#1976` at the next audit regen) remain unverified for the same reason.
