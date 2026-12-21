# Latest-run coverage — status at 2026-12-21T23:15Z

By: omp (desktop-081g9oh). Branch reviewed: `main`. Sports workflows are reviewed last, by instruction.

## What "latest run" means here

A verdict is based on the newest run **on `main`**. The workflow page on GitHub lists runs from every branch, and a red run on a fix branch is not a failure of the scheduled workflow. Three workflows in the tracking sheet are marked `RED` for this reason (see below).

## Coverage so far: 6 of 429 workflow files on `main` have a checked latest run

| State | Count |
|---|---|
| Workflow files on `main` | 429 |
| Latest run on `main` checked tonight | 6 |
| Not yet checked | 423 |

Checked tonight (6):

| Workflow file | Latest run on `main` | Result | Evidence |
|---|---|---|---|
| `torontoevent-spike-scanner.yml` | 50915552478, 21 Dec 22:33Z | success | `spike_scan attempt 1` returned JSON |
| `ops-db-egress-probe-hosted.yml` | 50915591833, 21 Dec 22:33Z | failure | `INSTALL: FAIL No module named 'pymysql'`. Fix in PR #2534, run 50915813405 on the branch: `LOGIN: OK` |
| `db-freshness-guardian.yml` | 50911401337 (#4758), 21 Dec 22:11Z | success | annotation `DB freshness GREEN - report written` |
| `alpha-weekly-validation.yml` | #37, 21 Dec (scheduled) | success | workflow page filtered to `main` |
| `audit3-evidence.yml` | #12, 21 Dec (scheduled) | success | workflow page filtered to `main` |
| `bt-backtest-trades-sync.yml` | #41, 20 Dec (scheduled) | success | workflow page filtered to `main` |

Not counted as checked, because the newest run on `main` has not been read: `sports-clv-closing-capture.yml` (no rows captured since 17 Dec, last priority) and the Spike Scanner test run 50919028064 on the PR #2539 branch (still queued at 23:05Z).

## The tracking sheet is out of date for at least these rows

Google Sheet `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM`, tab `GH ACtions`, compared with the files on `main` tonight:

| | Count |
|---|---|
| Rows in the sheet | 463 |
| Workflow files on `main` | 429 |
| In both | 419 |
| Sheet rows with no file on `main` (renamed, retired or deleted) | 44 |
| Files on `main` with no row | 10 |
| Newest review date on the sheet | 2026-12-16 |

- Rows to re-check first, by sheet verdict: `RED` 20, `SILENT_FAILURE` 22, `NEVER_RAN` 13, `INSUFFICIENT_EVIDENCE` 9, `NEEDS_ACTION` 6. That is 70 rows. 37 of them are trading or financial workflows.
- Three rows marked `RED` are green on `main`: `alpha-weekly-validation`, `audit3-evidence`, `bt-backtest-trades-sync`. Their failures were push runs on fix branches.
- Row 464, `sports-clv-closing-capture`, is marked `GREEN_VERIFIED`. No rows have been captured since 17 Dec (run 50897141150 and the 8 runs after it: `0 Pinnacle rows in the last 25h`).

The 10 files on `main` with no row: `audit4-page`, `deploy-penny-backend`, `deploy-php-snapshot`, `fix-survival`, `literal-secret-ratchet`, `measure-test-costs`, `ops-db-egress-probe`, `ops-db-egress-probe-hosted`, `ops-won-rows-probe`, `rapid-validation-CLAUDECODE_Feb152026`.

## Method limits found tonight

- **REST quota.** The `rate_limit` endpoint reported 4500+ remaining while calls were refused. The refusal headers show the real state: `X-Ratelimit-Remaining: 0`, `X-Ratelimit-Used: 5000`, reset at 2026-12-21T23:20:29Z. Judge the limit from the response headers, not from the `rate_limit` endpoint.
- **GraphQL** has a separate limit but cannot list workflows: `Repository` has no `workflows` field.
- **The pull ledger** (`reports/gha_pull_ledger.jsonl`) has 13 entries and none from today, so there is no record of what was fetched tonight.
- **Browser reads.** GitHub prints success as "completed successfully". A parser that looks only for "success" finds every failure and no success.

## Open

- 423 workflow files have no checked latest run.
- PR #2534 and PR #2539 are open and not merged.
- The newest runs on `main` for the 70 sheet rows listed above are not yet read.
