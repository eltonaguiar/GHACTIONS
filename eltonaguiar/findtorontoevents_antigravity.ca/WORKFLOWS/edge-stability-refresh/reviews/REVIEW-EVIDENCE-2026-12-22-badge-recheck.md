# edge-stability-refresh — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50703438669 — schedule, run_number 216, created 2026-12-21T00:49:57Z, completed 2026-12-21T00:52:30Z, conclusion `success`, head `421e9d477ee4eeb7a6c2f4316405fc4ad3c0819d`, branch `main`
- **Workflow:** `.github/workflows/edge-stability-refresh.yml` (workflow id 286529399), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50703438669
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-21-tick-T288-badge-batch-31-SILENT_FAILURE.md` (badge-only batch)
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `48198968784` at `2026-12-09T00:49:02Z`, prior note: 'badge-only T158: GREEN_VERIFIED on run 49048438903 - deployed 9 edge_stability files'

## Why this verdict (analysis from the re-adjudication report)

dashboard_payload variant ran: loaded 3487 usable closed picks, regenerated per-class edge_stability JSONs, committed `c1da05bb87d` (9 files) and pushed, then FTP-deployed 9 files to live `/audit` (`deployed 9 edge_stability files`). Content note: EQUITY and ETF verdicts were `DECAYING_EDGE`, others NO_EDGE/INSUFFICIENT_DATA/MIXED.

## Verbatim runtime log lines (runs: 50703438669)

Run 50703438669 (`gh run view 50703438669 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-21T00:52:17.4169723Z Loaded 3487 usable closed picks.
2026-12-21T00:52:17.4170729Z   CRYPTO     verdict=MIXED                n=  1700 PF= 1.09 WR= 42.7% Sharpe= 0.02  -> edge_stability_CRYPTO.json
2026-12-21T00:52:18.1953538Z [main c1da05bb87d] chore(edge-stability): daily refresh [skip ci]
2026-12-21T00:52:22.4323469Z Pushed successfully on attempt 1
2026-12-21T00:52:23.5250631Z deployed 9 edge_stability files
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50703438669`: id=50703438669 event=schedule status=completed conclusion=success created_at=2026-12-21T00:49:57Z run_started_at=2026-12-21T00:49:57Z updated_at=2026-12-21T00:52:30Z run_number=216 head_branch=main head_sha=421e9d477ee4eeb7a6c2f4316405fc4ad3c0819d html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50703438669
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `50703438669`, last_verified_run_id `50703438669`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
