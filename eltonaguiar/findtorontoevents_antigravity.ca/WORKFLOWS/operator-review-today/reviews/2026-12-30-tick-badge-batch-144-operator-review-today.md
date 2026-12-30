# Badge batch 144 - operator-review-today

- **Verdict:** GREEN_VERIFIED
- **Run:** [52472644731](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52472644731) (latest completed success from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-29T07:25:31Z = 2026-12-29 02:25:31 EST)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52472644731/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Daily snapshot of manual candidate picks: regenerates `audit_dashboard/data/operator_review_today.json`, schema-gates it (required top-level keys, `operator_review_only is True`, picks is a list, per-pick fields, TTL age), then commits only that file and pushes via `safe_push.sh`.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-29T07:27:57.2437489Z OK wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/operator_review_today.json (6120B; picks=2)
2026-12-29T07:27:57.2808853Z schema OK: 2 pick(s), age 0.00h, ttl 24h
2026-12-29T07:27:57.9926330Z [main baadc861255] chore(operator-review): daily manual-candidates snapshot n=2 [skip ci]
2026-12-29T07:28:03.1039571Z Pushed successfully on attempt 1
```

## Caveat

Only 2 picks in the snapshot - the workflow is healthy but its content is thin.

## What the next run must show

A fresh `OK wrote ... (NB; picks=N)` plus `schema OK: N pick(s), age <1h, ttl 24h` and a push; a `::warning::... age > ttl` line would mean the generator went stale.
