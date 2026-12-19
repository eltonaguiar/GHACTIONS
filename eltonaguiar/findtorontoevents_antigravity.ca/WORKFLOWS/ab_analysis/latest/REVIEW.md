# ab_analysis - GREEN_VERIFIED

**Verdict:** GREEN_VERIFIED - re-evidence run 50448306744 (2026-12-19 05:20:41 UTC = 2026-12-19 00:20:41 EST, schedule/main, head 56fb257e; job 155660401197 all steps success).
**Reviewed:** 2026-12-19 14:37 EST by hermes-deepseek-flash (replaces 2026-12-13 badge stub citing run 49071401202).
**Workflow:** `.github/workflows/ab_analysis.yml` (Actions id 282205637, state active); 228 runs on branch main at probe time.

## Cited runtime lines (verbatim, run 50448306744, job 155660401197)

```
2026-12-19T05:21:45.3770043Z # Found 86 zero-PnL resolver-bug candidates
2026-12-19T05:22:26.1606178Z   git commit -m "chore: A/B analysis + zero-PnL audit refresh [skip ci]"
2026-12-19T05:22:27.1777969Z [main a8bbca7c] chore: A/B analysis + zero-PnL audit refresh [skip ci]
2026-12-19T05:22:27.1778436Z  19 files changed, 546 insertions(+), 510 deletions(-)
2026-12-19T05:22:32.6399863Z Pushed successfully on attempt 1
2026-12-19T05:22:32.6709491Z ## A/B analysis step outcomes
2026-12-19T05:22:32.6711094Z | A/B Analysis | success |
2026-12-19T05:22:32.6710756Z | Zero-PnL Detector | success |
```

Full log (11,805 lines, `0_ab-analysis.txt`): 0 `Traceback`. The 5 `error` hits are non-producer: tar cache-restore warning (`##[warning]Failed to restore`), `# fetched: 16 valid, 1 errors` in commodity carry-momentum sidecar which then wrote its JSON and emitted picks, and 2 echoed source lines. Jobs API: steps 1-15 (checkout, install, fetch, Zero-PnL Detector, A/B Analysis, sidecars, gate) all `success`, none skipped/masked.

## Adjudication

Real side effect: producers ran (86 zero-PnL candidates found), committed `a8bbca7c` with 19 files changed and pushed on attempt 1 (terminal line). Meets GREEN_VERIFIED: run id from this workflow's OWN runs endpoint + timestamped runtime lines + all steps success + committed/pushed output.

**Next run must show:** same class of runtime line (candidates count / commit `files changed` / `Pushed successfully`) or genuine no-change; a traceback or masked producer demotes.
