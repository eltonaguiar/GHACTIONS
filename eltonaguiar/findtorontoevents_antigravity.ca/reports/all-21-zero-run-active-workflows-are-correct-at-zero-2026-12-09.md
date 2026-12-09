# All 21 zero-run active workflows are correct at zero — and the sweep mislabels them — 2026-12-09 (wakeup 82)

The census found 21 active workflows with **zero runs** in `created >= 2026-12-02` (7 days). That is not 21
unknowns. Classified by reading each file's `on:` block:

| class | count | examples |
|---|---|---|
| `workflow_call` only — reusable | 3 | `_dynamic-runner-template`, `_schedule-fields`, `gha-scan-job` |
| `workflow_dispatch` only — manual probes | 8 | six `ops-ftp-*`, `ops-htaccess-audit`, `runner-smoke-test-linux` |
| **monthly / quarterly schedule** | **8** | see crons below |
| `pull_request` + paths, never fired | 1 | `strategy-performance-no-regression` |
| GitHub-managed `dynamic/` | 1 | `copilot` |

## The eight that look broken and are not
| workflow | cron | meaning |
|---|---|---|
| `backup-verify` | `34 6 15 * *` | 15th of the month |
| `beta-portfolio-refresh` | `10 6 1 * *` | 1st |
| `h103-forward-logger` | `25 14 1 * *` | 1st |
| `ml-monthly-retrain` | `51 4 1 * *` | 1st |
| `monthly-calibrator-refit` | `34 7 1 * *` | 1st |
| `monthly-tournament` | `54 6 1 * *` | 1st |
| `secret-rotation-reminder` | `6 9 1 * *` | 1st |
| `value_resolver_quarterly` | `35 7 1 */3 *` | 1st of Jan/Apr/Jul/Oct |

Today is **2026-12-09**. The measurement window is **2026-12-02 → 12-09**. It contains **no 1st and no 15th**,
so a monthly cron cannot have fired. Zero runs is the correct observation, not a broken schedule. (The
quarterly one fires next on 2027-01-01.)

## What this means for the sweep's labels
`schedule-sweep.json` puts six of these in its `UNVERIFIED` class with `runs: 0, logs: 0`. But a workflow whose
cron has **no fire date inside the window** is not unverified — it is **out of window**, and that is computable
from the cron string without any API call. The honest label is `OUT_OF_WINDOW` / `BY_DESIGN`, and it should be
derived, not left as an unknown that inflates the "we cannot tell" bucket.

That is the same defect as the five phantom slugs and the disabled `ai-tournament-pipeline`: the sweep's class
vocabulary already has the right concepts (`SKIPPED`, `BY_DESIGN`, `NEVER_RAN`), but the rows are not being put
through them.

## The one that is genuinely questionable
`strategy-performance-no-regression` — `pull_request` with a `paths` filter, **no run in 7 days**. Unlike the
monthly ones there is no clock explanation: either no PR has touched its paths, or the filter does not match
what the gate intends to guard. One PR against those paths distinguishes it. Everything else in the 21 is
correct as it stands, and keeping them enabled costs nothing.
