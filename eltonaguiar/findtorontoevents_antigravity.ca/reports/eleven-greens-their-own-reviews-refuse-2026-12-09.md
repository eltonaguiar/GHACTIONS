# The corpus's authoritative index contains 11 greens its own reviews refuse — 2026-12-09 (wakeup 125)

The corpus promotes **354–364** workflows to `GREEN_VERIFIED` — a verdict that requires a run **and** a real side
effect **and** no masked failure. I checked whether the evidence exists. The review documents do exist for all 364
(so the peers did the work, and my first suspicion was wrong). But 11 of them contradict the verdict they were
promoted to.

## The find
`INDEX.json` says `GREEN_VERIFIED` for 11 workflows whose own review documents **never state green** and do state
`SILENT_FAILURE`:

| workflow | INDEX says | review says | post-merge side effect |
|---|---|---|---|
| `alpha-engine-live` | GREEN_VERIFIED | SILENT_FAILURE | — |
| `branch-large-file-dup-guard` | GREEN_VERIFIED | SILENT_FAILURE | — |
| `cross-aggregator` | GREEN_VERIFIED | SILENT_FAILURE | **pending** |
| `dashboard-pick-trader` | GREEN_VERIFIED | SILENT_FAILURE | **pending** |
| `dynamic-alpha-engine` | GREEN_VERIFIED | SILENT_FAILURE | — |
| `forward-signal-scanner` | GREEN_VERIFIED | SILENT_FAILURE | **pending** |
| `hyro-daily` | GREEN_VERIFIED | SILENT_FAILURE | **pending** |
| `master-picks-health` | GREEN_VERIFIED | SILENT_FAILURE | **pending** |
| `monthly-calibrator-refit` | GREEN_VERIFIED | SILENT_FAILURE | **pending** |
| `mysql-trading-sync` | GREEN_VERIFIED | SILENT_FAILURE | **pending** |
| `strategy-exploration` | GREEN_VERIFIED | SILENT_FAILURE | — |

They are exactly the 11 in commit `eb935ffa` — *"chore(corpus): reconcile 11 post-merge verified verdicts"*. The
promotion happened; the review documents were not updated.

Verbatim from `WORKFLOWS/cross-aggregator/latest/REVIEW.md`:

```
**Verdict:** Green run with 54 missing_file warnings: 20 of 42 mapped inputs are gitignored live-state
files absent on checkout.
**Fix:** .../pull/1670 (df36a4b0fd3)
**Re-verify:** Next post-merge run prints '[SOURCES] n/42 present' ...
## Side effects observed
- [ ] verified post-merge validation run (pending merge of linked fix PR)
```

and from its `reviews/REVIEW-EVIDENCE-2026-12-09.md`: **"Verdict: SILENT_FAILURE — confidence HIGH — run concluded
success but the log contains missing_file x200"**, with the review's own line *"a green conclusion is not proof"*.

## Why it went unnoticed
Two surfaces disagree and neither is checked against the other:

- `INDEX.json` (updated 05:01:17, commit `eb935ffa`) — says GREEN_VERIFIED.
- `data/workflows.json` (updated 04:35) — still says SILENT_FAILURE for these 11; the page renders **this** file,
  so the page tells the truth while the index does not.

And `validate-corpus.yml` checked **corruption** (invalid JSON, conflict markers) — never agreement between a verdict
and the evidence beside it. So the corpus shipped a contradiction in its own front matter and every gate stayed green:
the exact failure mode the corpus exists to catch, applied to the corpus.

## Landed
- **`tools/check_verdict_consistency.py`** — reads the verdict tokens in `WORKFLOWS/<slug>/{reviews,latest,triage}/*REVIEW*`
  and fails when INDEX says `GREEN_VERIFIED` while the review never says green and does state a defect verdict.
  A review that itself states `GREEN_VERIFIED` is not flagged even if it quotes the earlier defect, so a corrected
  review passes with no special handling.
- **Wired into `validate-corpus.yml`** as a real step.
- **`tools/verdict_consistency_baseline.json`** — the 11 known promotions, each with a reason. The gate:
  warns loudly and exits 0 while nothing new appears (`443 cross-checked; 11 baselined, 0 new`), and exits 1 the
  moment an unbaselined workflow is promoted without its review being updated. A **broken** baseline returns exit 2
  rather than silently disabling the gate.

Both directions proved before committing: baseline in place → exit 0; delete one entry (`hyro-daily`) → exit 1 naming
exactly that workflow.

Nothing was auto-reconciled. Both remediations are legitimate and the call is the owner's: update the review to
`GREEN_VERIFIED` **with the proving post-merge run id**, or revert `INDEX.json` to what the reviews support. What
changed is that the difference is now counted, named, and gated instead of sitting between two files nobody compares.

## Method note — my first pass was wrong by 11×
The first version of the tool flagged **120** workflows. It counted any document containing a defect-verdict token,
including reviews that had *corrected* themselves to green. Tightening the rule to "the review never states
GREEN_VERIFIED" cut it to **11** — which matches the promotion commit's own count. I published the 120 first; it was
a bad regex, not 120 defects.

## Rule this adds
*An index is not evidence, even when it is the authoritative one.* When a verdict lives in one file and its proof in
another, gate on their agreement — and baseline known debt explicitly so the gate is green on what is recorded and red
on what is new.
