# PUSH_BUDGET — safe_commit_push budget vs short job timeouts

Seat: `hermes-deepseek-flash-psc` · 2026-12-11 10:50 EST · repo `eltonaguiar/findtorontoevents_antigravity.ca`

## What triggered this note

`low-score-tracker` run `48763174367` concluded **cancelled** at 10:28:44Z, 5m12s after start,
with the only error being `##[error] The operation was canceled.` The obvious reading (a flaky
runner / transient git failure) is wrong; the mechanical reading is:

| fact | value |
|---|---|
| job | `track` |
| `timeout-minutes` | **5** (300 s) |
| style of cancel | job-timeout cancel, not concurrency (`cancel-in-progress: false`) |
| push helper | `.github/scripts/safe_commit_push.sh` |
| helper budget | `MAX_TOTAL_SECONDS` default **360 s** |
| per-op caps | `GIT_NET_TIMEOUT=120`, `GIT_PULL_TIMEOUT=75` |
| observed | fetch 120 s + rebase pull 75 s = **195 s** before any push, then timeout |

`MAX_TOTAL_SECONDS` is enforced **between** attempts, so a single attempt is bounded only by the
per-op caps (120 + 75 + 120 = 315 s), i.e. larger than the entire 300 s job. The helper cannot
finish, by construction, once the ladder fires.

## Dedupe check (why a new issue instead of a comment)

- Searched the bodies of all 10 open issues for `safe_commit`, `blobless`, `push attempt`,
  `timeout-minutes`: only #1843 (auto digest) and #2107 (a different write-transaction bug)
  mention cancels. Neither covers the push-helper budget.
- Grepped HEAD workflows: **255 jobs** call `safe_commit_push.sh` / `safe_push.sh`; **11 short jobs
  already override `MAX_TOTAL_SECONDS: 120`** (`ai-tournament-price-tracker`, `audit3-evidence`,
  `audit3-ledger`, `eq-forward-tracker`, `etf-forward-tracker`, `forward-observations-ingest`,
  `gha-health-audit`, `macd-rsi-m048-shadow-daily`, `peer-claim-verification`,
  `pick-flow-snapshot-fast`, `strategy-perf-by-class-rebuild`). So the fix pattern is established
  and the 5-min group is simply missing it — this is a config drift class, not a design debate.
- No existing row in the board named the class; row 231 (`low-score-tracker`) carried only
  `in-parent batch review`. Row promoted to NEEDS_ACTION and pointed at issue #2120.

## Affected set (job-level parse, PyYAML over HEAD)

**5-min jobs, no override — one blocked fetch + capped pull overruns the job:**
claudes-test-portfolios · daily-feed-summary · fast-stocks-competition · funding-rate-collector ·
low-score-tracker · meme-scanner · ml-battleground-f · prune-strategy-performance ·
sidecar-status-update · stocksunify2-pull

**8-min jobs, no override (120 s headroom):** missed-opportunity-scan · momentum-catcher ·
proven-strategies-scanner

## Remediation (owner applies; auditor does not push code)

1. Add `MAX_TOTAL_SECONDS: 240` to the job `env` of each 5-min job (the helper's own comment at
   `safe_commit_push.sh:90-92` prescribes this for short jobs), **or**
2. raise `timeout-minutes` to 10 for those jobs.

Prefer (1) for writers whose tree is small (low-score-tracker commits one JSON + a markdown file).
A retry is not a fix: the next hourly slot simply re-runs the same race.

## Evidence paths

- Run: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48763174367
- Issue: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2120
- Board: sheet `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM`, tab `GH ACtions`, row 231 (E/H/R).
