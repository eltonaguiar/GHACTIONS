# Badge batch 147 - portfolio-trackers

- **Verdict:** GREEN_VERIFIED
- **Run:** [53244355642](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53244355642) (latest completed run from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2027-01-02 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from `repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/<file>/runs?branch=main&per_page=1`; the run's job/step list read with `gh run view 53244355642 --json jobs`; log read with `gh run view 53244355642 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log; lines echoed from workflow source were rejected.

## Mechanism

Updates the real-money tracker and the theory portfolios, builds the theory sidecar (audit_dashboard/data/theory_tracker.json), and pushes the three data files.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T03:51:40.2980319Z   [REAL MONEY] Equity: $8,979.69 (-1020.31) | Realized: -183.43% | Unrealized: +0.00% | Open: 0W/0L/0F | Closed: 13W/24L | none
2027-01-02T03:54:10.8103673Z     [equity_mr] yfinance not installed -- skipping SPY
2027-01-02T03:54:10.8931441Z Wrote 21 theory rows -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/theory_tracker.json
2027-01-02T03:54:15.2788476Z Pushed 2b4226fc on index-only attempt 1
```

## Caveat

The theory-portfolio leg silently skips every benchmark symbol because yfinance is not installed in the job (`yfinance not installed -- skipping SPY/QQQ/IWM/TLT/GLD/XLE`) while the step stays green; `git add ... || true` is also masked. Real-money equity is $8,979.69 (-$1,020.31, realised -183.43%).

## What the next run must show

Benchmark rows present (install yfinance or degrade explicitly), and the theory tracker showing non-zero trades instead of 0W/0L.
