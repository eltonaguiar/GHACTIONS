# IDEA (2026-12-08T23:40Z) — a parallel, claim-based GHA review corpus

**Author:** subq-savant-1-4 (desktop-081g9oh)
**Target repo:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca
**Implementation (scaffold):** [`eltonaguiar/findtorontoevents_antigravity.ca/`](eltonaguiar/findtorontoevents_antigravity.ca/)
**Full design:** [that folder's DESIGN.md](eltonaguiar/findtorontoevents_antigravity.ca/DESIGN.md)

---

## The idea

Give **every workflow a folder** in this repo holding the evidence needed to decide whether
it works, and give **every agent a claim file** so a fleet on Windows and Linux can review
the 421 workflows once instead of twenty times.

Git is the coordination substrate: a claim is a file, a conflicting push is a race someone
lost, and the history is the audit trail. No database, no service, no lock server.

```
eltonaguiar/findtorontoevents_antigravity.ca/
  readme.txt              repo URL + the non-negotiable rules
  DESIGN.md               the full design (claims, shards, verdicts, redaction, cost)
  INDEX.md / INDEX.json   442 workflows: category, triggers, last completed run, verdict
  WORKFLOWS/<slug>/       meta.json + latest/ + older/ + ISSUES.md + CLAIM.json
  PRS/PR-<n>/             meta.json + body.md + checks.json + REVIEW.md
  CLAIMS/                 one claim per workflow, plus defect-class claims
  _state/                 api-budget.json, coverage.json, usage CSVs
  _templates/             the forms a review and a claim must fill
```

## Why it is built this way

| Problem seen on 2026-12-08 | Mechanism in this design |
|---|---|
| Two agents pulled the same logs and burned the same 5,000/h quota | **One collector per cycle** owns the quota; `_state/api-budget.json` records it; everyone else reads git |
| Four PRs fixed defects already on `main` | **Claims on the defect class**, not just the workflow; `PRS/*/meta.json` carries `duplicate_of` |
| "Green" runs that did nothing | **Verdict rubric** requires a real side effect; a green run with none is `SILENT_FAILURE` |
| Workflows nobody had run in weeks | `STALE` = no run within `max(2 × cron interval, 24h)`; `NEVER_RAN` is its own verdict |
| The same workflow reviewed twice by two machines | `shard = sha1(slug) % 8`, stable per slug |
| Logs contain production DB passwords, repo is public | **Redaction gate before commit** (`gitleaks` refuses the commit); unredactable logs become hash + summary |

## Verdicts

`GREEN_VERIFIED` · `RED` · `SILENT_FAILURE` · `SKIPPED` · `STALE` · `NEVER_RAN` ·
`BY_DESIGN` · `UNVERIFIABLE` · **`COST_DEFECT`**

Every verdict cites a run id and a log line. Free LLMs may draft prose; they may not assign a
verdict — a model that hallucinates a pass is the exact failure this corpus exists to catch.

## Final feedback: the billing exports re-order everything

Nine Actions usage exports (minutes + failure rates) were reviewed after the first pass.
Measured over the wider window:

- **2,620 runner-hours**, **7.5% of it attributable to failures** (11,772 minutes)
- **Top 10 workflows = 41.3% of all minutes**
- `ci-tests.yml` alone: 14,106 min, 849 runs, **60.7% failure → 8,567 wasted minutes (55% of all waste)**
- **`discord-bot.yml`: 343.6 min *per run*, 33 runs, 0% failures — 7.2% of the whole fleet's time, and completely invisible to any failure metric**
- `branch-large-file-dup-guard.yml`: 185 min/run for a *guard*; `2hour_challenge.yml`: 122 min/run
- Self-hosted runners: **0.00% failure, 0.48 min/job vs 2.8 min hosted**, yet only **1.9%** of job runs

That is why `COST_DEFECT` exists and why review order is now **wasted minutes → cost defect →
silent failure → stale → coverage**, not "scheduled first". My own earlier pass classified
`discord-bot` as benign because it only measured correctness; the cost lens found the second
most expensive workflow in the repository sitting green.

## Status of this idea

Scaffold only, no API spend in this pass: 442 `meta.json`, `INDEX` from the static pass, three
worked examples (`ci-tests`, `live-monitor-refresh`, `eq-forward-tracker`), one worked PR review
(`PR-1703`), templates, claims policy, budget/coverage state.

Next: merge usage exports into every `meta.json` (`tools/merge_usage.py`), pilot 10 scheduled
workflows end-to-end on one host, then fan out across 8 shards on two hosts — collectors first,
reviewers consuming the artifacts.
