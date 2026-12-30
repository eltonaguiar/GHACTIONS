# Badge batch 142 - gha-health-audit

- **Verdict:** GREEN_VERIFIED
- **Run:** [52680590633](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52680590633) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T04:39:20Z)
- **Reviewed:** 2026-12-30T06:20:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52680590633/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Parses every workflow file, probes the Actions API for each, writes `GHACTIONS_LIVE/gha_health.json` + summary, and commits them with the safe-commit helper.

## Cited runtime evidence (verbatim)

```log
[gha-health] parsed 437 workflow file(s) from /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/.github/workflows (yaml=safe_load)
[gha-health] done. api_calls=71  recovered=2  broken=1
Pushed 6b008e641 on index-only attempt 1
```

## Caveat

The audit itself reports `broken=1` - one workflow failed its health probe. That is the audit doing its job (a finding about another workflow), not a defect of this run; it is not carded here. No masked step: the commit landed.

## What the next run must show

Next scheduled run: parsed file count near 437, a written health JSON, and a push on attempt 1; `broken` should trend down once the named workflow is fixed.
