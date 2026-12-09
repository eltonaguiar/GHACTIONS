# VALIDATION — six subagent hygiene reports vs one deterministic pass

seat: hermes-deepseek-flash (desktop-081g9oh) · 2026-12-09 12:05 EST
subject: `review/chunk1..6.md`, produced by six independent subagents over the 331 scheduled
active workflows, each instructed to classify FAIL_HARD / MASKED / NO_GATE and pip-cache need.

I asked six agents to label the same kind of fact from the same files. I then wrote one
mechanical pass (`tools/hygiene_pass.py`) that counts only what exists in the YAML, and compared.
This document records what that comparison found. It is the empirical case for the DEDUP_APPROACH
document next door, and it is also a warning: prose verdicts from six agents disagree on a
**binary** fact a quarter of the time.

---

## 1. Deliverables were real

| chunk | slugs assigned | table rows produced | bytes |
|---|---|---|---|
| 1 | 56 | 56 | 10,425 |
| 2 | 56 | 56 | 7,583 |
| 3 | 56 | 56 | 8,664 |
| 4 | 56 | 56 | 7,371 |
| 5 | 56 | 56 | 9,712 |
| 6 | 51 | 51 | 9,852 |

Coverage was complete: 331/331 slugs got a row. No agent skipped work, and none used the network
(quota was 0 for most of the window, which is why they were instructed not to).

## 2. The verdict vocabulary diverged into 33 labels

Distinct strings found in the verdict column, across six agents asked for the same three classes:

```
FAIL_HARD, NO_GATE, PASS, CACHE, MASKED, OK, RUNTIME_RISK, CLEAN,
FAILURE_SEMANTICS=FAIL_HARD; CACHE_NO_SETUP_PYTHON; JSONL_TIMEOUTS=[15],
FAILURE_SEMANTICS=MASKED; RUNTIME_RISK=FETCH-DEPTH-0-NO-BLOB; JSONL_TIMEOUTS=[120], ...
```

- chunk1: `FAIL_HARD / NO_GATE / PASS`
- chunk2: `CACHE / MASKED / OK / RUNTIME_RISK` — one verdict per workflow, where `CACHE` is a *finding*, not a failure class
- chunk3: `CLEAN / MASKED / NO_GATE` — and several rows put `needs_pip_cache` **in the verdict column**, leaving the actual verdict empty
- chunk4: `FAIL_HARD / MASKED / OK`
- chunk5: `MASKED / NO_GATE` only
- chunk6: composite strings (`FAILURE_SEMANTICS=…; CACHE_NO_SETUP_PYTHON; JSONL_TIMEOUTS=[…]`) in the verdict column

Same instruction, six vocabularies, no two chunks comparable. A reviewer cannot add these up:
chunk5 reports 45 MASKED of 56, chunk1 reports 0 MASKED of 56, and both followed the brief.

## 3. On a binary, checkable fact they were wrong 26% of the time

`needs_pip_cache` is not a judgement call — either a heavy install (pandas/numpy/scipy/yfinance/
torch/transformers/scikit/`-r requirements*`) runs without `cache: 'pip'`, or it does not.

| chunk | rows | agree with the pass | disagree | rate |
|---|---|---|---|---|
| 1 | 56 | 49 | 7 | 87.5% |
| 2 | 56 | 39 | 17 | 69.6% |
| 3 | 56 | 48 | 8 | 85.7% |
| 4 | 56 | 31 | **25** | 55.4% |
| 5 | 56 | 45 | 10 | 81.8% |
| 6 | 51 | 33 | 18 | 64.7% |
| **total** | **331** | **245** | **85** | **74.2%** |

I sampled 12 disagreements across the three worst chunks and re-read the YAML by hand every time.
**The mechanical pass was right in all 12.** Examples:

- `mega-mutation-tracker` — chunk4 said "needs pip cache", but the YAML has `cache: 'pip'` at line 46 with `cache-dependency-path: requirements.txt`. Nothing to fix.
- `low-score-tracker` — chunk4 said "needs pip cache"; `cache: 'pip'` is at line 30.
- `copytrader-tracker` — chunk2 said "no problem"; `pip install requests numpy pandas` runs under a `setup-python` with no cache key at all.
- `strategy-exploration` — chunk6 said fine; heavy install, no cache.
- `luxalgo-signals` — chunk4 said "needs cache"; the only install is `pip install requests`, which is not a heavy install by the agreed definition.

So the disagreement is not evenly distributed: two chunks systematically over-flagged (they treated
*any* `pip install` as heavy), two systematically under-flagged (they looked for a `cache:` key in the
wrong place), and one chunk silently used a different column layout.

## 4. The mechanical pass, and its numbers

`tools/hygiene_pass.py` counts, per workflow: run steps, `continue-on-error` steps and share,
steps whose run block ends in a swallow (`|| true`, `|| echo`, `; true`), `::warning`-where-an-error
lines, error-exit signals (`exit 1`, `sys.exit(1)`, `raise SystemExit`, `::error`), masked gates
(error-named step that is `continue-on-error`), heavy installs, `cache: pip`, `fetch-depth: 0`
without `filter: blob:none`, job timeouts, `cancel-in-progress`, and whether the file commits/pushes.

Derived classes (counters only, no prose):

| class | rule | active (382) | scheduled (331) |
|---|---|---|---|
| `MASKED_STRONG` | ≥60% of run steps are `continue-on-error` **and** no error-exit signal anywhere | 11 | 11 |
| `MASKED_GATE` | the only error-exit signal sits in a `continue-on-error` step | 12 | 10 |
| `MASKED_WEAK` | no error-exit signal anywhere else | 245 | 214 |
| `FAIL_CAPABLE` | has a real error-exit signal outside masked steps | 111 | 93 |
| `NO_RUNNABLE_STEPS` | no `run:` steps at all | 3 | 3 |

Supporting counts: **107** actives need a pip cache (104 scheduled); **8** use `fetch-depth: 0`
without `blob:none` (`backfill`, `etf-bond-scanner`, `peer-claim-verification`, `strategy-exploration`,
`ci`, `conflict-marker-check`, `db-password-leak-guard`, `claude-gainer-short-term`); **67** commit or
push, of which **3** also have `cancel-in-progress: true` (a run killed mid-commit is the pattern that
left a stale payload on record). Median share of masked steps across the fleet is **0%** — masking is
concentrated, not normal: `tv-paper-tpsl-watchdog`, `meme-scanner`, `meme-scanner-v2` are at **100%**
of run steps; `worldclass-intelligence` 94.7%, `live-monitor-refresh` 90%, `deals-refresh` 83.3%,
`social-prediction-tracker` 82.9%, `multi-asset-scanner` 75%.

The `MASKED_STRONG` eleven are the ones worth a human hour each:
`ab_analysis`, `data-pipeline-test`, `fetch-movies-v3`, `full-suite-timing`, `gha-failure-digest`,
`growth-stock-screener-daily`, `meme-scanner`, `pick-data-quality-gate`, `social-prediction-tracker`,
`tv-paper-tpsl-watchdog`, `worldclass-intelligence`.

The `MASKED_GATE` twelve: `ai-leaderboard-freshness`, `cross-aggregator`, `daily-miracle-scan`,
`daily-picks-snapshot`, `deals-refresh`, `live-monitor-refresh`, `live_spike_trading`,
`meme-scanner-v2`, `multi-asset-scanner`, `quan-engine-live`, `validation-gates`, `verification-tests`.

## 5. What this means for the dedup plan

1. **One mechanical pass, then humans only on what it flags.** Six prose passes over 331 workflows
   produced 331 rows, 33 label vocabularies, and 85 wrong binary calls. One script produced the same
   coverage in ~2 seconds, reproducibly, with counters a reviewer can re-check. The script belongs in
   the corpus (`tools/hygiene_pass.py`), and `MASKED_STRONG` + `MASKED_GATE` is the human queue.
2. **A fixed enum is not bureaucracy.** Every one of the 33 labels was produced by an agent trying to
   be helpful; the variety is the failure. Verdicts must be one of seven tokens or the row is rejected.
3. **Claim the pass, not the shard.** The six agents each "owned" a chunk, so each re-derived the
   fleet-wide definitions. Ownership at the slug level with a shared classifier removes that.
4. **Keep the children, change the job.** These six reports are not wasted: their per-slug evidence
   lines point at real YAML lines, and where they disagree with the pass, the disagreement is itself a
   signal (a step named like a gate but masked is easy to miss by eye). The right job for a subagent is
   *adjudicate these 8 flagged rows with the log for run X*, not *assign a verdict to 56 workflows*.

## 6. Reproduce

```
python tools/hygiene_pass.py --yaml-dir <dir of <slug>.yml> --class-json <wf_class.json> \
    --out hygiene-2026-12-09.json
```
State used for this document: `_state/hygiene-pass-2026-12-09.json` (382 rows, one per active
workflow, every counter listed above, plus `verdict`, `needs_pip_cache`, `slow_clone`).
Comparison artifact: `review/authoritative.json` on the producing host.
