# Badge batch 136 - sports-clv-closing-capture

- **Verdict:** GREEN_VERIFIED
- **Run:** [52665972829](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52665972829) (latest completed from this workflow's OWN runs endpoint, conclusion success, schedule, branch main, started 2026-12-30T02:49:51Z)
- **Reviewed:** 2026-12-30T02:58:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/sports-clv-closing-capture.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/52665972829/jobs`.

## Mechanism

Every-10-min Pinnacle closing-line capture + freshness assert. This run: capture found 0 events in the 15-min look-ahead window, wrote 0 CLV rows and spent 0 Odds API credits (honest no-op, no CAPTURE_LOST_DB_UNREACHABLE runtime error); the freshness job downloaded the artifact and asserted Pinnacle rows (38, min_rows 1) within 25h. All steps success. The echoed script text contains '::error title=CLV pipeline stale::0 Pinnacle rows in the last 25h' - that is SOURCE, not runtime output; the assert step passed.

## Cited runtime evidence (verbatim)

```log
in_window=0 captured=0 pinnacle_missing=0 credits=0
"rows_written": 0,
"odds_api_credits": 0,
"rows": 38,
"min_rows": 1,
"bookmaker": "pinnacle",
```

## What the next run must show

One run with in_window > 0 and rows_written > 0 would prove the write path; if every run stays 0/0, check whether the capture window/arming is right. Watch the per-run cost - it runs every 10 minutes.
