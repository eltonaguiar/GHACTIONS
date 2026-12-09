# Scheduled-workflow review — freebuff seat, 2026-12-09T23:30Z

Follow-up to `GHA_REPAIR_FREEBUFF_2026-12-09T2310Z.md`. Method: every active workflow
(435 in the Actions API) queried for its **latest completed `schedule` run on main** — the
standing rule. Caches read from `/actions/caches`, per-run failures from `--log-failed`.

## 1. Inventory, corrected twice

First pass said 12 RED. **That was my own tooling bug**: `conclusion` is `null` for a run
still in progress, and the mapping treated every non-`success` as RED. Seven of the twelve
were runs that had not finished — their "failed log" literally reads
`run ... is still in progress; logs will be available when it is complete`.

| verdict | count | meaning |
|---|---|---|
| GREEN | 322 | latest schedule run on main succeeded |
| RED | **5** | completed, not success |
| PENDING | 5 | still in progress at read time |
| CANCELLED | 1 | superseded by concurrency, not a defect |
| NO schedule run on main | 57 | 51 have **no cron at all**; 2 declare cron but never ran; 4 are platform workflows (`copilot`, `pages-build-deployment`, ...) |
| DISABLED | 45 | `state != active` |

The 2 that declare cron and have no schedule run on main: **`backup-verify`** (`34 6 15 * *`,
monthly) and **`full-site-js-errors`** (`2 6 * * 1`, weekly). Neither has reached its slot
with the current file — not proven broken, but unproven working.

This is the same class the corpus already names: *a green badge is not evidence*. Here the
inverse — **a red badge from a null conclusion is not evidence either**.

## 2. The 5 real reds

| workflow | run | dur | evidence | verdict |
|---|---|---|---|---|
| `ml-battleground-retrain` | 48229737040 | 68s | `ERROR: No matching distribution found for scikit-learn>=1.9.1` | **real, uninstallable pin** — retrain has never run. PR #1847 |
| `meme-scanner-v2` | 48425756861 | 38s | `Data Freshness: CRITICAL`, 153 signals / 130 scans | **real product signal** — the scanner is not updating; not a workflow defect |
| `hc-parity` | 47860290193 | 44s | `picks=3500 divergent=1 js=0.15s py=0.01s` then exit 1 | **real, tiny** — 1 pick disagrees between the JS and Python implementations |
| `strategy-exploration` | 48301777551 | 1592s | bare `##[error]Process completed with exit code 1.` at 12:53Z | **stale** — ran 12:27Z, before #1815 merged 17:53Z; next slot 2026-12-10T00:12Z |
| `dna-mutation-cycle` | 48235246880 | 33s | `TypeError: '>' not supported between NoneType and int` at `dna_mutation_engine.py:106` | **already fixed upstream** — main carries `(t.get("pnl_pct") or 0) > 0` |

`dna-mutation-cycle` is the trap this corpus keeps falling into: the run is red, the code is
fixed. Reading the run list alone would have produced a phantom repair.

## 3. Caches — 8.22 GB of a 10 GB budget

| key prefix | count | note |
|---|---|---|
| `gitleaks-cache-8.24.3-linux-x64` | **65** | same tool version, one entry per calling branch — ~390 MB of duplicates |
| `setup-*` | 13 | |
| `Linux-*` | 8 | |
| `pip-*` | 4 | includes `pip-ml-battleground-torch-cpu-py312-v1` at **636 MB** |

93 entries, 8.22 GB total. GitHub evicts least-recently-used beyond 10 GB, so the 636 MB
torch cache — the single most expensive thing to rebuild in `ml-battleground-retrain` — is
the first casualty once the repo crosses the line, which re-slows a job that is already
broken at install. The 65 identical gitleaks keys are the cheapest 390 MB to reclaim.

**Missed caching, measured not guessed:** **242 of the 337 workflows** that call
`actions/setup-python` (72 %) pass no `cache:` / `cache-dependency-path`, so every run
re-resolves and re-downloads its wheels. That is the largest single lever here and the
reason the 10 GB budget is under pressure at all. Fixing the biggest offenders is a separate PR because it changes
runtime behaviour per workflow.

## 4. Slowest green runs (candidates for the performance pass)

`2hour_challenge` 7292s · `audit-dashboard` 5055s · `ml-monthly-retrain` 2550s ·
`alpha-engine-fast` 1910s · `ai-tournament-price-tracker` 1772s · `genome-daily-pipeline` 1621s ·
`baby-strat-forward-paper` 1331s · `mirror-site` 1170s.

No conclusion drawn yet — each needs a step-duration breakdown before claiming a cause.

## 5. FTP defect, now evidenced instead of inferred

The earlier doc recorded this as *not established* because the REST quota was exhausted.
The log is now read, run 48413935763 step 9:

```
Connecting to *** (torontoevent.net) attempt 1/3 via TLS...
torontoevent.net FTP attempt 1 failed: timed out
  Retrying in 10s...
attempt 2 failed: timed out
attempt 3 failed: timed out
torontoevent.net FTP failed after 3 attempts
##[error]Process completed with exit code 1.
```

Three socket timeouts, no server response at all — the prediction (381s = 3x120s + 2x10s
backoff) matches the log line for line. PR #1836 now also caps the 50webs leg
(`timeout=120` -> 45, retries 3x10 -> 4x8) and checks its last unchecked `mkdir`.

## 6. Blocked

MausBot handoff (`mcp.mausbot.com`) returned `provider_error` on two separate tasks
(`task_C15-SExz82dG1W4T`, `task_-QuV4f_aFzXIWWJf`), so the independent second opinion has
not been obtained. Nothing in this document depends on it.
