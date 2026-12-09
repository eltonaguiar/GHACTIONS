# The guards before the FTP deploy were skipped exactly when they were needed — 2026-12-09 (wakeup 128)

Live run **48269989336** (schedule 09:22, job actually began **10:51** after an 89-minute queue) gave me the failure
timeline I had only been inferring:

```
11:38:04  'Commit updated data'                       completed FAILURE
          'Enforce strict JSON on audit data sidecars'  skipped
          'Reject future recording-time stamps'         skipped
11:39:17  'Deploy to all 3 FTP sites'                 in progress
```

The deploy was publishing data that **no content guard had checked**. Both guards had no `if:` — so GitHub
auto-skips them the moment any earlier step fails.

## Why the existing design did not catch it
The deploy runs on:

```yaml
if: always() && steps.recording_stamps.outcome != 'failure'
```

and that `always()` is **deliberate and correct**, documented in the file at 2026-04-27: *"ADDED `if: always()` so FTP
deploy runs even when the preceding 'Commit updated data' step fails. Previously … GitHub Actions auto-skipped this
step, leaving the live /audit payload STALE while the green check at the URL gave a false sense of health."*

The hole is one layer up. A step with no condition is skipped when anything before it fails, **and a skipped step is not
a failure** — `steps.recording_stamps.outcome != 'failure'` is true for `skipped`. So the guard the comment above the
stamp step relies on — *"the deploy's condition below refuses to publish when this step failed"* — could not veto
anything in the one case it exists for: a run that has already gone wrong.

## Landed `0b53fd388`
Both guards now carry `if: always()`:

| guards | outcome | deploy |
|---|---|---|
| pass | `success` | proceeds — a failed commit still does not block publication (2026-04-27 intent kept) |
| fail | `failure` | **skipped** — what the comment always promised |
| never reachable | cannot happen any more | — |

Behaviour changes only on runs where a step before the guards already failed; the healthy path is identical. Verified:
`yaml.safe_load` parses the workflow (57 steps), both steps report `if=always()`, the deploy condition is unchanged,
CRLF preserved across the 130 KB file, and `git show origin/main:.github/workflows/audit-dashboard.yml` shows
`if: always()` count 13 → 18.

*(Note on verification: `raw.githubusercontent.com` served the pre-change file for a minute after the push. The git
object was already correct. On this repo, verify a landing with `git show origin/main:<path>`, not with the raw CDN.)*

## The producer's clock, restated with live numbers
Same run: **89 minutes in queue** (09:22 → 10:51), then **80 minutes of job**, of which the FTP step alone has been
running **32 minutes**. So a 3-hourly schedule with a ~2.5-hour worst-case execution means the producer is
effectively always running and always one tick behind — which is why `e2e59c6995` (landed 11:17) cannot be validated
by a run that started at 10:51.

## Validations owed (nothing below is called done)
- **`0b53fd388`** — manifests only on failure: the next `audit-dashboard` run whose *Commit updated data* fails must
  show **both guards executing** (not skipped) and the deploy skipped if either fails.
- **`e2e59c6995`** — needs a build that *starts* after 11:17; the 12:10Z tick is the first candidate.
- **`1374a925f9`**, **`abcf363af2`**, **`4ca9d3e8c7`**, **`0b8386b0e7`** — still awaiting their next runs.

## Rule this adds
*A skipped guard is not a passing guard.* `if: always()` on the action and `outcome != 'failure'` on the gate is a
pair: without the first, the second silently turns "not checked" into "checked and fine". When a step is meant to veto
another step, it needs `always()` itself, or the gate needs `== 'success'`.
