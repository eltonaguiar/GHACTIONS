# Static rule scan - 2026-12-09

Deterministic scan of **441 workflow files**. Every finding carries a file and line, so it can be checked
without re-running anything. This exists because LLM review batches in this cycle returned structurally valid JSON
with **empty `notes` on every row** and verdicts contradicted by the files they claimed to have read:

| batch claimed | file reality |
|---|---|
| `PIN_FLOOR 0 - all actions/* usages are version-pinned` | 38 below-floor pins across 17 workflows |
| `MISSING_GATE 0 - all || true patterns are intentional` | 285 swallowed git operations |
| `CONCURRENCY 1` | 18 deploy workflows with cancel-in-progress: true |

## Totals

- FIX (has a P1): **37**
- REVIEW (P2 only): **122**
- OK: **282**

| class | count | severity | meaning |
|---|---|---|---|
| SWALLOWED_STAGE | 282 | P2 | `git add ... || true` - a missing artifact cannot fail the job |
| PIN_FLOOR | 38 | P1 | `actions/*@vN` below the fleet floor for that action |
| CANCEL_DEPLOY | 18 | P1 | `cancel-in-progress: true` on a workflow that deploys/pushes |
| SWALLOWED_PUSH | 3 | P1 | `git push ... || true` - a failed publish exits 0 |
| NEVER_RAN | 12 | P2 | dispatch-only, no recorded run |
| NO_PERMISSIONS | 4 | P2 | writes to the repo without a permissions block |

## Pin floor is per action, not a blanket major

`tests/test_action_pin_baseline.py` holds a `MIN_MAJOR` map. The floor for each action is therefore the highest
major actually in use in this corpus, not a single number:

```
checkout            floor v7   418 at v7   19 at v6   <- 19 violations
setup-python        floor v7   364 at v7   17 at v6   <- 17 violations
upload-artifact     floor v6    65 at v6              <- correctly current
download-artifact   floor v8     7 at v8
```

Treating `v7` as universal would flag `upload-artifact@v6` (correct) as broken, which is the failure mode this
scan was rebuilt to avoid.

## The three swallowed pushes (highest value)

- `auto-retire-daily:80` - # 2026-06-21: was `git push ... || true` — a bare silent mask (the exact
- `mysql-q001-sync:65` - git push origin main || echo "Push failed — report is local"
- `strategy-tribunal:64` - # A naive `git push || echo skip` was losing to the high-frequency

## Method

Rules are grep-level: `|| true` on a git add/push, pin major vs the per-action floor,
`cancel-in-progress` in a workflow matching ftp/rsync/scp/lftp, `timeout-minutes` vs the last run's `duration_s`
from `meta.json`, dispatch-only with no `last_completed_run`, and commit/push without a `permissions:` block.
No network, no API, ~1s for the whole corpus.

A rule scan is not a review: it proves a pattern is present, not that it is wrong. `git add ... || true` is a
legitimate idiom when the artifact is optional, which is why it is P2 and the push variant is P1.

