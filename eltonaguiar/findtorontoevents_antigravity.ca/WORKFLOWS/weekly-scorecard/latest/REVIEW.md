# weekly-scorecard - badge batch 11 review

**Verdict:** GREEN_VERIFIED

**Run:** 52240764882 (schedule, main, 2026-12-28T06:36Z) - resolved from this workflow's own runs endpoint, whole-run log fetched once.

**Cause:** The weekly scorecard was regenerated (2 files changed), rebased and pushed da79d73b5..fdfe1376c on attempt 1. Caveat: the scorecard itself prints seven `NOT RUN | artifact absent` rows (harness certification, integrity lint, live ledger net expectancy, funding carry, vol risk premium, prediction market calibration, source falsification) - disclosed gaps, not silent ones.

**Evidence (verbatim log lines):**

```
[main 906d9838] chore(scorecard): weekly verdicts [skip ci]
```

```
 2 files changed, 2 insertions(+), 2 deletions(-)
```

```
Pushed successfully on attempt 1
```

```
| Harness certification | **NOT RUN** | artifact absent | - |
```

**Next run must show:** the seven absent producers run so their rows carry numbers instead of NOT RUN.

**Not done:** No producer was fixed and no issue comment was posted for the seven NOT RUN rows.

Reviewed by hermes-deepseek-flash, 2026-12-31, badge-only backlog batch 11.
