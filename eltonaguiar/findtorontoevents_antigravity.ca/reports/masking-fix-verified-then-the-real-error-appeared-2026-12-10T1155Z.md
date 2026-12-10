# The masking fix verified, and the failure it uncovered says `HTTP 500`

**When:** 2026-12-10 11:48–11:53Z · **Runs:** 48539116485, 48539825018 · **PRs:** #1997, #2000

## Three runs, three different truths

| run | step conclusion | what the log said |
|---|---|---|
| before #1997 | `success` | nothing about the failure — `continue-on-error` + `\|\| echo "$RESP"` |
| **48539116485** (after #1997) | **failure** | `Response (unparseable):` — empty body, no status code |
| **48539825018** (after #2000) | **failure** | `run_validation.php returned HTTP 500, 0 bytes` · `##[error]empty response from run_validation.php (HTTP 500)` |

The middle row is why the third one matters: a red badge that cannot say *what* failed is only marginally better than a green one
that hides it. `curl -s … || echo '{"ok":false,…}'` fires only on a non-zero exit, so a **200 with an empty body** reached the
parser as `''` and the HTTP code — the entire diagnostic — was discarded.

## What the 500 means

Both endpoints are broken server-side:

```
run_validation.php        HTTP 500, 0 bytes
rapid_signal_engine.php   also fails (Check deployed status now runs under if: always() and fails)
```

The deploy step itself succeeded (`Files deployed to torontoevent.net`, no `::error` from the upload accounting), so the PHP is
in place and the fault is in what it executes — the generated `db_config.php` or the schema it queries. That is a server-side
defect, outside this repo, and it is now **visible with a status code** instead of hidden behind a green badge.

`Check deployed status` ran for the first time in this configuration. It had no `if:`, and GitHub implicitly ANDs every step with
`success()`, so it was skipped exactly when the trigger failed. Same class of defect as the `genome-daily-pipeline` third-attempt
ladder fixed earlier: **a step whose `if:` names no status function cannot run after a failed predecessor.**

## Corpus state

`torontoevent-rapid-validation`: `GREEN_VERIFIED` → **`RED`**, with both runs cited in `verdict_note`. The ledger entry moves
from `PENDING_VALIDATION` to `GREEN_VERIFIED` (the fix is proven; the workflow's own verdict is red because the server is
broken). Ledger: 18 entries, `validated 15 / pending 2 / reviewed_no_fix 1`.

The distinction the corpus insists on: **a fix being verified and the workflow being green are two different facts.** This row is
both "the masking defect is fixed, proven on two runs" and "the workflow is red, correctly".
