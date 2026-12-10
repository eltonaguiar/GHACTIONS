# The corpus cannot reproduce its own defect verdicts: 0 of 6 cite a run whose log it kept

**Measured 2026-12-10T13:38Z**, entirely from local files — no API quota.

## The finding

| | |
|---|---|
| workflows with *any* stored log | **427 / 460** |
| defect rows (RED / SILENT_FAILURE / MASKED / COST_DEFECT) | 6 |
| defect rows whose verdict note cites a run id | 5 |
| **defect rows where a cited run id has a stored log** | **0** |
| defect rows citing no run id at all | 1 (`alpha-engine-live`) |

Between them those six rows hold **27 stored logs** — and not one is for a run their verdict cites. The archive is
populated, but not for the runs that matter.

## Why this defeats the corpus's own premise

The corpus exists because "logs expire upstream, so keep them". A defect verdict that cites `48265950286` is only
re-checkable if `runs/<slug>/logs/48265950286_*.log.gz` exists. None do, so **answering "is this still broken?" costs API
quota every single time** — the exact cost the archive was built to avoid. Three of these rows (`quant-auditor-fast-pr`,
`branch-large-file-dup-guard`, `strategy-performance-no-regression`) are precisely the ones I could not progress this session
while the token's core bucket sat at 0/5,000.

The mechanism is mundane: a review quotes the live log at review time, and the collector's retained log is from a different
run — often an older one. Nothing ever asserted the two matched.

## The gate that would have caught it

`tools/check_defect_log_evidence.py`:

- reads `INDEX.json` for rows with a defect verdict, extracts every run id from `verdict_note`, and requires
  `runs/<slug>/logs/<runid>_*.log.gz` to exist;
- **report-only by default** (`--fail` to enforce) so a known backlog cannot block publishing;
- carries a `--self-test` with a negative case — an **unbacked** defect must be reported, a **backed** one must not, and a
  GREEN row must be ignored. Verified: `self-test: unbacked defect caught, backed defect passes, green ignored -- OK`.

Its first real run:

```
defect rows: 6 | unbacked: 5 | cite no run id: 1
  ::error:: COST_DEFECT     audit-dashboard       cites 48269989336, 48504566889, 48545724713   holds 7 other logs
  ::error:: RED             branch-large-file-dup-guard  cites 48213939782, 48266193824, 48284437176  holds 2
  ::error:: RED             quant-auditor-fast-pr        cites 48265922231, 48496218503, 48497131696, 48543376436  holds 8
  ::error:: RED             strategy-performance-no-regression    cites 48265950286, 48284557385  holds 0
  ::error:: SILENT_FAILURE  worldclass-pipeline   cites 48401342749, 48418691638, 48418710393   holds 5
  ::warning:: alpha-engine-live cites no run id, so it cannot be reproduced at all
```

Note it is **not** registered in `check_gate_selftests.py`, and correctly so: that gate scans the *FTE repo's workflows* for
corpus tools they invoke. Nothing invokes this tool, so it is a corpus-side audit, not a workflow gate.

## What it implies for the backlog

Every defect verdict needs its cited run's log archived before the verdict can be called settled. That is 5 log fetches —
cheap once quota returns, and it converts 5 verdicts from "asserted" into "reproducible".
