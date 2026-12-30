# Badge batch 142 - ghcopilot-paper-monitor

- **Verdict:** GREEN_VERIFIED
- **Run:** [52686531802](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52686531802) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T05:25:00Z)
- **Reviewed:** 2026-12-30T06:20:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52686531802/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Tests the paper monitor, records sealed prospective observations, commits `audit_dashboard/data/ghcopilot_paper.json`, deploys the monitor page over FTP, and uploads the ledger artifact.

## Cited runtime evidence (verbatim)

```log
28 passed in 1.20s
{"candidates": {"CRYPTO": "high_trust_momentum", "EQUITY": "smart_money_accumulation", "ETF": null, "BOND": null, "FOREX": null, "COMMODITY": null, "FUTURES": null}, "observations": 2, "errors": []}
[main 553ae608] data: GHCOPILOT sealed prospective ledger [skip ci]
Pushed successfully on attempt 1
Uploaded /audit/ghcopilot_paper.html
Artifact ghcopilot-prospective-ledger successfully finalized. Artifact ID 18214351092
```

## Caveat

Only 2 observations this run and candidate strategies exist for 2 of 7 asset classes (the rest `null`) - thin coverage, but `errors: []` is explicit and the ledger commit, FTP deploy and artifact are all real. A pip retry line during install is a transient index timeout, not a failure.

## What the next run must show

Next scheduled run: 28 tests passing, `errors: []`, a ledger commit pushed on attempt 1, both FTP uploads, and the artifact finalized.
