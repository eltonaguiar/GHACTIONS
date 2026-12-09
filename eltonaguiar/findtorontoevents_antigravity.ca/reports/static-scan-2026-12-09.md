# Static rule scan - 2026-12-09 (CORRECTED)

This supersedes the first version of this report, which overstated three results. The rule engine was unchanged;
the classification was wrong. Corrections are listed first because the previous numbers were merged and may have
been quoted.

## What the first version got wrong

| first version claimed | corrected | why |
|---|---|---|
| 38 below-floor pins, P1 | **0 active**, 38 in residue | every one sits in a `.yml.disabled` / retired / draft file;
| | | the pin test globs `*.yml`, so it correctly never sees them |
| 3 swallowed `git push` | **0 active** | two hits were *comments* describing the pattern that was removed;
| | | the third is in a disabled file. The scanner now skips comment lines |
| 285 swallowed git ops | 282, **270 active** | unchanged in substance, but the activeness split was missing |

## Current findings, split by whether the file actually runs

| class | total | active | severity | meaning |
|---|---|---|---|---|
| SWALLOWED_STAGE | 282 | **270** | P2 | `git add … || true` - a missing artifact cannot fail the job |
| CANCEL_DEPLOY | 18 | **18** | P1 | `cancel-in-progress: true` on a deploying workflow |
| PIN_FLOOR | 38 | **0** | P2 | below-floor pin - residue only, nothing live |
| NEVER_RAN | 12 | **1** | P2 | dispatch-only, no recorded run |
| NO_PERMISSIONS | 4 | **4** | P2 | repo writes without a `permissions:` block |
| SWALLOWED_PUSH | 1 | **0** | - | none live |

## The one class that is genuinely active and P1: cancel-on-deploy

18 active workflows set `cancel-in-progress: true` while their job set deploys or pushes. Observed impact is small
but real - 9 cancelled runs across 4 workflows in the retained history:

```
audit-dashboard                    2 / 12
deploy-riseoftheclaw               3 / 50
torontoevent-deploy-riseoftheclaw  3 / 26
fix-ghost-cards                    1 / 2
```

A cancellation during an FTP/rsync deploy can leave a half-published site, so the setting is worth flipping on
those four even though the rate is low.

## Reading this correctly

A rule scan proves a pattern is present, not that it is harmful. The activeness column matters more than the
severity: 38 pins and 12 never-ran files look alarming until you see that 37 of them are residue that no runner
will ever load. Quote the **active** column, never the total.

