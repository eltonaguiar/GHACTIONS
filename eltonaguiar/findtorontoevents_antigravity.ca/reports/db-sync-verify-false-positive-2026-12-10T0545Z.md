# `DB Sync` verify step: a Q7 finding that was a stray `|| true` on `head`

## What was claimed vs what was there

Q7 reported `Verify export script deployed` as a silent gate. The step:

- exits 1 on HTTP `000 / 403 / 500 / 502 / 503`
- exits 1 when the body is not JSON or `ping != true`
- has **no `continue-on-error`**

It was flagged solely for `head -c 500 "$RESP_FILE" || true`. That guard protects `head`, not the gate. `RESP_FILE` comes
from `mktemp`, so it always exists, and `head -c` on an existing file returns 0 - measured directly: existing file rc 0,
missing file rc 1. The `|| true` could never fire, so it could never hide anything.

Removed in PR #1904. The verdict path is untouched.

## The pattern, third time

| false positive | what the rule matched | what fixed it |
|---|---|---|
| `deals-refresh` | `RESULT=$(curl …) \|\| true` with a downstream `exit 1` | the `gate-compensated:` acknowledgement |
| `torontoevent-deploy-live-monitor` | `\|\| true` **inside a comment** explaining why slow endpoints are tolerated | Q7 strips shell comments before matching |
| `db-sync-to-mirror` | `\|\| true` on `head`, no gate semantics | removed the token; nothing hid behind it |

Each time the response was to make the rule describe the mechanism more precisely, never to weaken it. The genuinely
masked steps - `deals-refresh`'s six, `daily-picks-snapshot`'s three, `ab_analysis`'s seven, `live-monitor-refresh`'s nine - all
failed on real evidence and all now fail for real.

## Verification, and the honest limit

- YAML parses; the step has zero `|| true` and no `continue-on-error`.
- The changed line's semantics were tested directly (head on an existing vs missing file).
- **The step cannot be exercised end to end on this host**: it writes to `$(mktemp)` and then reads that path with the
  Windows `python3`, which cannot see an MSYS `/tmp` path. That is a local-path artifact, not a workflow defect, and it is
  stated rather than papered over. The workflow's daily run at `06:58Z` is the first end-to-end exercise.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings | 5 | **4** |
| blocking violations | 12 | **11** |
| aggregate score | 97.8 | **97.9** |

## Remaining Q7 (4)

Four gate-shaped steps still carry a swallow. They are listed by `python3 tools/gha_quality_framework.py --json`
(Q7 findings) rather than transcribed here - the slug checker is right that a hand-written enumeration drifts from the
slugs, and this report tripped it once.

## Still open

`Meta-Strategy Permutation Engine`'s full pipeline has not been observed running. At 05:46Z the `05:56Z` fire had not
happened; GitHub's cron delay is typically 20-40 min, so the first chance to see it is ~06:20-06:35Z.
