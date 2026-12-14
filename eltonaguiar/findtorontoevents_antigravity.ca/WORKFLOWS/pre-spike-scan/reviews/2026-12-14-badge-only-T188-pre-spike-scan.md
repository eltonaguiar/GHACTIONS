# badge-only T188 - `pre-spike-scan`

- run: [49310753540](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49310753540)
- event: schedule created `2026-12-14T14:35:34Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T14:36:25.0302503Z Scan complete: 0 picks | 27 pre-filtered | 0 fetch-failed`
- supporting: `2026-12-14T14:36:16.3078584Z 14:36:16 [INFO] Pre-spike scan | stage=EARLY | 27 tickers | min_score=60`
- supporting: `2026-12-14T14:36:25.0304743Z 14:36:25 [INFO] Saved 0 picks → /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/STOCKS/scanners/data/pre_spike_picks.json`
- supporting: `2026-12-14T14:36:25.4357030Z [main 86cf0eca] auto: pre-spike scan 2026-12-14T14:36:25Z [skip ci]`
- note: Cron `26 12,13,14 * * 1-5` (weekdays), 406 runs. 27 tickers, stage=EARLY, min_score=60, 0 picks, 0 fetch-failed; wrote pre_spike_picks.json, commit 86cf0eca (1 insertion), pushed attempt 1. Footgun noted: step command is `python pre_spike_detector.py --force || echo "Pre-spike scan error (non-fatal)"`, so a real crash would still exit 0/green; no error in this run.
- run id resolved from this workflow's own `pre-spike-scan.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 14:30 EST
