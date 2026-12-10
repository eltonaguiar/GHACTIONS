# torontoevent-backtest-and-deploy - evidence review 2026-12-10 (supersedes 2026-12-09)

**Verdict: GREEN_VERIFIED**
**confidence MEDIUM-HIGH** - every marker class from the 2026-12-09 review was re-tested against a post-fix run and is
absent from the log; the run also exercised the repair of a gate that could not fail.

## Why the verdict moved

The 2026-12-09 review graded this `SILENT_FAILURE` from three log classes:

| class | 2026-12-09 | re-measured 2026-12-10 |
|---|---|---|
| `module_not_found` (`No module named 'sklearn'`) | 127 | **0 at runtime** |
| `http_404_410` (delisted symbols: NKLA, SQ) | 68 | upstream 404s for symbols that no longer quote - not a workflow defect |
| `timeout` (deepen fetch / rebase) | 4 | **0** |

The sklearn class is remediated in the workflow itself:

```yaml
- name: Install dependencies
  run: |
    # scikit-learn: ml_signal_ranker trains the RandomForest ranker; without it
    # every run logged "RF training failed: No module named 'sklearn'" and fell
    # back to heuristic weights (24 findings/48h).
    pip install yfinance pandas numpy "ccxt>=4.3.80,<4.4" requests statsmodels scikit-learn joblib
```

The only occurrences of the string in run `48489178814` are that comment, echoed as part of the step script.

## A second defect found and fixed on 2026-12-10

`Verify torontoevent.net deployments` had an `if`/`else` whose two arms printed the same line:

```bash
if [ "$status" = "200" ]; then echo "   $url ($status)"; else echo "   $url ($status)"; fi
```

No `continue-on-error`, no always-succeed fallback - **a gate that cannot fail with no mask to detect**, which is why the
Q7 mask rule never matched it. A failed FTP upload was indistinguishable from a live deploy on the workflow that publishes
`kimi-claw/`, `riseoftheclaw.html`, `updates/` and the dashboard payload.

Fixed in PR #1916: non-200 emits `::error`, increments a counter, and the step ends with
`::error title=N deployment URL(s) not live::` + `exit 1`. `permissions: contents: write` was also added - the workflow
commits results and had inherited the repository's write-all default.

## Run under review (post-merge, on `main`)

- run id: `48489178814` (event `push`, the #1916 merge)  conclusion: `success`
- step `Verify torontoevent.net deployments`: `success`, printing all four URLs and `all 4 deployment URLs live`
- marker classes `sklearn` / `RF training failed` / `ModuleNotFoundError` / `timed out`: **0 runtime occurrences**

## What the next run must show

`all 4 deployment URLs live` in the verify step, and no `RF training failed` line in `Run Tier 1 backtests`. If either
reappears the verdict drops back to SILENT_FAILURE.

## Provenance

- run id `48489178814`, log read in full (1,459 lines)
- measured URLs 2026-12-10T06:45Z: `kimi-claw/` 200, `riseoftheclaw.html` 200, `updates/` 200, `kimi-claw/data/dashboard_data.json` 200
- prior review preserved at `REVIEW-EVIDENCE-2026-12-09.md`; this document supersedes its verdict, not its evidence
