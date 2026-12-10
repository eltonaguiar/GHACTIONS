# 313 green rows cite a run id without quoting a log line

**When:** 2026-12-10 ~13:00Z · **Metric:** `data/reviews.json` → `quotes_log`

## The measurement

Every `GREEN_VERIFIED` row that cites a run id now has a review document — that part is complete. What is not complete is
*evidence*: scanning the documents for a fenced block or a blockquote (the two ways this corpus records a cited line) leaves
**313 green rows whose only support is a run id**.

That is the same number the corpus already publishes from the other direction: `data/reviews.json` reports
`{"review_docs": 445, "cites_run_id": 430, "states_verdict": 441, "quotes_log": 99, "meets_rubric": 77}` — i.e. **99 of 445**
documents quote a log line. A run id tells you which run to look at; it does not tell you what the run did.

## Two rows converted this cycle

**`academic-strategies-daily`** — run 48311306009:

```
Total: 41 picks
61987 alpha_engine/data/priority_picks.json
n_picks: 41
```

**`adaptive-trust-tuner`** — run 48302028999:

```
Rebasing (1/1)
88fcddb87..7f286e678  HEAD -> main
Pushed successfully on attempt 1
```

Both were pulled from `gh run view <id> --log` with runner boilerplate filtered out (`git config`, `includeif`, `Post job
cleanup`, credential-config paths). Each document now states what a *failing* run would print instead — `Total: 0 picks`, or a
retry attempt > 1 with no `Pushed successfully` line.

Effect on the published metric: `quotes_log` 98 → **99**. `meets_rubric` stayed at **77**, which is worth stating rather than
hiding: the rubric counter is stricter than "a fenced block exists", and two documents that look complete to a human do not
move it. Rather than tune documents until the counter likes them, the honest reading is that the counter and the human
definition disagree, and that gap is itself worth a look in a later pass.

## What I deliberately did not do

**I did not generate citations for the other 311.** It would be trivial to fetch each run's log, pick the lines containing
digits, and append them to every document — and it would destroy the value of the metric, because a citation that was chosen to
satisfy a regex rather than to support a verdict is noise wearing a receipt. The corpus already carries a written rule against
this in the context of `_writer` laundering; the same reasoning applies to a quoted line.

The backlog is now a stated number (313) instead of an implied one, and converting it is line-by-line work at roughly two rows
per cycle.
