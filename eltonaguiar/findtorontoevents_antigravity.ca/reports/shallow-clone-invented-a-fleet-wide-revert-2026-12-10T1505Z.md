# I built a freshness gate on a shallow clone and it invented a fleet-wide revert

**Written 2026-12-10T15:05Z, before publishing the claim it withdraws.**

## What I was trying to do

Four rows today turned out to have been fixed on `main` before I diagnosed them (`scripts/fred_macro.py`,
`rapid-validation-CLAUDECODE_Feb152026.yml`, `strategy-performance-no-regression`, `quant-auditor-fast-pr`). The common
failure is that **nothing records when a workflow file last changed**, so a verdict can describe code that no longer exists.

So I wrote two tools:

| tool | job |
|---|---|
| `tools/collect_workflow_mtimes.py` | last-change date per workflow file on a ref, chunked + resumable because `git log -1 -- <path>` costs ~0.6 s on this repo |
| `tools/check_evidence_freshness.py` | flags any row whose cited run predates its own file's last change; 5 negative self-tests |

## What it produced — and why it was wrong

First run: **243 stale, 0 fresh, 159 unknown**, with **every file stamped `2026-12-10T14:17:25Z`**. Three claims followed, and
I nearly published all three:

1. *"A commit `2d50c902f632` named 'ML Reviver: 8 picks' touched 53,640 files."*
2. *"That commit's parent has 0 workflow files — the tree was emptied and re-added."*
3. *"`73ce5df9`, the commit 352 failing workflows shared on 2026-12-09, also has parent 0 workflows: the zero-job failures are
   caused by workflow identities being destroyed and re-created."*

Claim 3 was the tempting one — it would have "explained" the 355-workflow burst that has been unexplained since 12-09.

## Why all three are artifacts

The clone I measured in, `C:\Users\zerou\findtorontoevents_repo`, **is shallow — 67 boundary commits**:

```
git rev-parse --is-shallow-repository   ->  true
.git/shallow                             ->  67 commits
git log -1 --format=%P 2d50c902f632      ->  (empty)
git log -1 --format=%P 73ce5df9          ->  (empty)
```

Both shas **are** boundary commits, so:

- `git log -1 -- <path>` returns the **boundary commit** for every file whose real change is below the horizon. Three
  unrelated files returned the *identical* stamp and the *identical* commit. That is what "243 stale / 0 fresh" was: one
  boundary timestamp compared against 243 older run dates.
- `git show --name-only <boundary>` lists **the whole tree**, because with no parent every path reads as added. "53,640 files"
  is the size of the repo, not of the commit.
- `%P` is empty **because it is the boundary**, so `ls-tree <sha>^` had no tree to read and "0 workflow files" was the
  absence of a parent, not an emptied tree.

**Nothing here says anything about how the repo is written.** The 2026-12-09 burst remains unexplained; I have withdrawn the
explanation rather than keep it.

## What changed so it cannot recur

- `collect_workflow_mtimes.py` now **refuses a shallow clone** (`exit 2`, with the reason) unless `--allow-shallow` is passed,
  and when forced it stores boundary hits as `null`, never as a date.
- `check_evidence_freshness.py` **refuses a map marked `shallow: true`** and says it cannot answer.
- `_state/workflow-mtimes-origin-main.json` is quarantined: `shallow: true`, `boundary_commits: 67`, an `invalid_reason`, and
  every value nulled.
- Both guards were exercised, not assumed: the collector exits 2 with the message above, the gate exits 2, and the 5-case
  self-test still passes.

**The gate's logic survived** — the four class rules (file newer than run → stale; older → fresh; missing mtime → unknown,
never fresh; BY_DESIGN exempt) are tested and correct. What failed was the **input**, which is the failure mode this corpus
exists to catch in other people's pipelines.

## The rule I already had and did not apply

> *"If the clone is shallow, never quote a `git log`/commit count — paginate the API or write '≥ N within the visible window'."*

I wrote that rule, and 0.6-second lookups on a 380k-commit repo should have been the tell: the history was 67 commits deep,
not 380k. **Speed that is too good is a measurement, not a convenience.**

## Separately: `worldclass-pipeline` verified (not withdrawn)

Run `48401342749` (schedule, success, 7 jobs, every step success or skipped) is a SILENT_FAILURE for a different reason —
**five enrichment scripts fail inside it** and the workflow downgrades each to a `::warning::`:

```
[fred_macro] ERROR: FRED fetch failed for T10Y2Y: 400 Client Error: Bad Request …
wwws | WARNING: Request failed (attempt 3/3): 403 Client Error: Forbidden for url: …house-stock-watcher-data…
```

- **FRED: 7/7 series return 400** and become `N/A (no data)` in the macro overlay. FRED answers 400 (not 401) for an
  unregistered key, so this was indistinguishable from a bad request. **Already fixed on `main`** — `scripts/fred_macro.py`
  lines 88-102 now surface `resp.json()["error_message"]` and cite "five indistinguishable failures in worldclass-pipeline".
  The next run (cron `45 20 * * 1-5`) must print the actual cause; until then the key's validity is **unverified**, and the
  `FRED_API_KEY` entry in the local key file is a **label with an empty value** (my earlier note that a working key was stored
  there is wrong).
- **`scripts/onchain_analytics.py` crashes** on `Access denied for user 'ejaguiar1_stocks'@'172.190.109.211'` (1045) and is
  swallowed by the same optional-enrichment wrapper.
- Also failing in that run: `finbert_sentiment.py`, `cusum_detector.py`, `congress_tracker.py`, `options_flow.py`.

So this row's green means **the core ran**, not **the intelligence was collected**. Its push runs are 5/5 failure while
schedule is 3/3 success — the same push-vs-schedule split measured in `_state/run-not-started-2026-12-10T1305-1325Z.json`.
