# volatile-alt-scanner — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50790154869 — schedule, run_number 4589, created 2026-12-21T11:25:34Z, completed 2026-12-21T14:36:20Z, conclusion `success`, head `6356579c6215ffec8af028fc40350de0c50bed5c`, branch `main`
- **Workflow:** `.github/workflows/volatile-alt-scanner.yml` (workflow id 281987823), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50790154869
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-21-tick-T289-badge-batch-32-GREENVERIFIED.md` (badge-only batch)
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `49178835663` at `2026-12-13T23:27:39Z`, prior note: 'badge-only T159: GREEN_VERIFIED on run 49178835663 - [Qualify] 0 tokens passed volatile alt filters; 235 perp markets loaded, real-empty market warning'

## Why this verdict (analysis from the re-adjudication report)

Generated 7 signals, wrote volatile_alt_picks.json, quality gate rejected all 7 (legitimate), committed `b48078f53` and pushed on attempt 1.

## Verbatim runtime log lines (runs: 50790154869)

Run 50790154869 (`gh run view 50790154869 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-21T14:36:04.2109172Z [Signals] Generated 7 raw signals
2026-12-21T14:36:04.2109480Z [Save] Wrote 7 signals to volatile_alt_picks.json
2026-12-21T14:36:04.2113161Z [QUALITY GATE] All picks rejected by quality gates
2026-12-21T14:36:10.0469917Z Pushed successfully on attempt 1
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50790154869`: id=50790154869 event=schedule status=completed conclusion=success created_at=2026-12-21T11:25:34Z run_started_at=2026-12-21T11:25:34Z updated_at=2026-12-21T14:36:20Z run_number=4589 head_branch=main head_sha=6356579c6215ffec8af028fc40350de0c50bed5c html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50790154869
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `50790154869`, last_verified_run_id `50790154869`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
