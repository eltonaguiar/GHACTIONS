# 124 → 10: the silent-failure worklist, after four independent filters — 2026-12-09 (wakeup 58)

## The chain of discounts, each measured not argued
| # | filter | surviving |
|---|---|---|
| 0 | reviews report `SILENT_FAILURE` | 140 |
| 1 | only those on rows published `GREEN_VERIFIED` / `PROVISIONAL_GREEN` | 124 |
| 2 | drop the 83 self-declared "markers only" (confidence MEDIUM) → 57 asserting (all HIGH) | 57 |
| 3 | of those, only rows still on green in the index | 38 |
| 4 | drop workflows edited on/after the review date (24 of 38 changed) | 14 |
| 5 | **drop flags whose every cited log line lacks the class signature** (4 of 14) | **10** |

## The 4 that are refuted by their own evidence
| workflow | class | why |
|---|---|---|
| **bond-agent** | module_not_found | cited line is source code documenting a fix — `sys.path.insert(...)  # anchored, not cwd…`; no `No module named` |
| **deploy-competition-to-site** | missing_file | `missing_file` matched on a line that does not read as a missing file |
| **pick-monitor-30min** | missing_file | same class, same gap |
| **prediction-quality-tracker** | missing_file | same class, same gap |

A review is supposed to satisfy *"a verdict cites a run id and a log line"*. These four do cite a line — the
line just does not show the failure. Formal compliance, substantive failure.

## The worklist: 10 workflows whose evidence survives every filter
| workflow | supported citation blocks | classes |
|---|---|---|
| **audit-dashboard** | **7** | module_not_found, missing_file, http_401_403, http_404_410 |
| ai-model-portfolios-daily | 4 | http_401_403, http_404_410, rate_limited, timeout |
| academic-strategies-daily | 3 | module_not_found, http_401_403, http_404_410 |
| ab_analysis | 1 | traceback |
| forward-ledger-sync | 1 | module_not_found |
| master-automation-scheduler | 1 | module_not_found |
| ml-feedback-retrain | 1 | missing_file |
| ops-ftp-locate | 1 | missing_file |
| paper-pilot-daily | 1 | missing_file |
| runner-smoke-test-linux | 1 | module_not_found |

**`audit-dashboard` leads with 7 supported blocks** across four classes — consistent with it being the
workflow that also has the worst cost and failure profile (80.7 min median, 65 % non-success). The other nine
carry a single supported citation each, which is enough to open them and not enough to conclude anything.

## Why this is the number to use
Every discount above is mechanical and re-runnable:

- the marker/asserting split comes from the reviews' own confidence field
- the commit-date filter is one API call per workflow
- the signature check is string containment against the class name in the cited block

None of it required judgement about whether a failure "matters". So `10` is not my opinion of severity — it
is the set that survives evidence that can be checked.

## What I still did not do
Promote, demote, or re-classify anything. The corpus still publishes 354 `GREEN_VERIFIED` and reports 14
`SILENT_FAILURE`; this document says which 10 of the difference are evidenced. Changing them remains a
recorded product decision — but the decision now has a worklist of ten instead of a number of 124.
