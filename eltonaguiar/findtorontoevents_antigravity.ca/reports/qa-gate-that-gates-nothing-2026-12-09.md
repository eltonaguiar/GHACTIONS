# A QA gate that gates nothing — 2026-12-09 (wakeup 119)

`qa-market-validation.yml` runs hourly: **222 runs / 2,177 min** in the usage window at ~9.8 min each. Its header
claimed:

> *"Fails the build to stop unvalidated PnL from reaching the dashboard."*

**Nothing implements that.** Verified three ways on main:

| check | result |
|---|---|
| workflows referencing `qa-market-validation` or `qa_ledger` | **only itself** |
| `audit_trail/dashboard_generator.py` references to `qa_*` | **0** — the payload build never consults the ledger |
| `audit-dashboard.yml` `needs:` / `workflow_run` on this job | **none** |

So a RED ledger run is an **advisory signal in the Actions UI and nothing else**: the dashboard publishes regardless.

Its only machine output makes the same point from the other side: `tools/qa_ledger.py` writes exactly one file,
`audit_dashboard/data/qa_market_validation.json` (L34, L329), **overwriting it every run**, and no file in the repo
reads it — only `qa_ledger.py` itself names it. An hourly job that overwrites a single artifact cannot accumulate
history; it only keeps the snapshot fresher, and nothing consumes the freshness.

## Landed `65b346de3a` — comment correction, not a behaviour change
The header now states what is true and lists the three checks, plus what a real fix would require. Changing the
gate itself means making the dashboard build fail or skip when the latest ledger run is RED — that is a policy
decision, and I am not taking it unilaterally (same precedent as the deploy-gate revert and `2hour_challenge`).

## The decision this leaves open
Two coherent options, and they are mutually exclusive:

1. **Make it a gate.** Add `needs:` / `workflow_run` so the dashboard build refuses to publish when the latest
   ledger run is RED. Cost stays at ~36 runner-hours per month because it becomes load-bearing.
2. **Make it cheap.** If nothing reads the artifact and nothing consumes the signal, drop the cron to daily. The
   file is overwritten each run, so hourly vs daily changes only how stale the single snapshot can get — and no
   consumer exists to care.

What is *not* coherent is the current state: hourly cost for an artifact nobody reads and a control nobody wired.

## Rule this adds
*A comment that describes a control is not the control.* Before trusting "fails the build to stop X", grep for the
dependency — `needs:`, `workflow_run`, or a consumer of the output. If none exists, the gate is documentation.

## Validations still pending
`e2e59c6995` (template read confirmed at `dashboard_generator.py:19070`; no build since the commit), `1374a925f9`
(no `ai-model-portfolios-daily` run), `abcf363af2` (next copy-trader run).
