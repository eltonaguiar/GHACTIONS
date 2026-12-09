# Conflict-marker-check: a wrong optimization, its revert, and a quota failure — 2026-12-09 (wakeup 12)

## What I changed, and why it was wrong

`94ba3899` removed `'*.json'` from `conflict-marker-check.yml`'s `push.paths`, reasoning that
machine-written JSON is the repo's highest-churn file type and that the unfiltered `pull_request`
trigger would still catch markers at merge time.

**Two things wrong with that:**

1. **The file's own header is the rebuttal.** This workflow was written because a *442-file unresolved
   merge put conflict markers into JSON*, `json.load` swallowed the ValueError, and the non-crypto
   dashboard silently showed **13 / 1357 active picks**. JSON is the founding case. I removed the
   protection a guard was created for, without reading why the guard exists.
2. **It would not have reduced the frequency anyway.** Last 100 runs: **99 `pull_request`, 1 `push`**,
   over a 5h16m window ≈ **450 runs/day**. Data commits carry `[skip ci]`, so the push trigger barely
   fires. I optimized the 1%.

## The revert is queued, not landed
I attempted the revert immediately and **hit the GitHub API quota: 0 / 5000 remaining**, reset
**2026-12-09T04:43:11Z**. A `contents` PUT cannot be made until then. The revert restores `'*.json'`
and records the measurement in place so nobody repeats the mistake.

**Exposure while it sits:** the `pull_request` trigger is unfiltered, so every PR is still scanned at
merge time — the path a conflict actually takes. The gap is only a direct, human, non-`[skip ci]` push
of a JSON file to main during this ~24-minute window.

## What the frequency question actually has as an answer

| workflow | runs | driver |
|---|---|---|
| `deploy-competition-to-site.yml` | **27,696** | push(paths) + `workflow_run` on 6 parents |
| `no-stale-db-passwords.yml` | 10,873 | push `**/*.py` |
| `conflict-marker-check.yml` | 10,295 | **99% `pull_request`** (unfiltered), ~450/day |
| `deploy-findcryptopairs-ftp.yml` | 8,295 | `workflow_run` on NOW Scanner (2/h) |
| `alpha-gainer-capture.yml` | 7,533 | cron 2/h |
| `now-scanner.yml` | 7,515 | cron 2/h |
| `deploy-riseoftheclaw.yml` | 7,510 | cron 2/h |

**Correction to my wakeup-9 table:** I reported `deploy-findcryptopairs-ftp` (8,295) as the most-run
workflow. It is **not** — `deploy-competition-to-site.yml` has **27,696**, 3.3x more. My "frequency
table" was built from a hand-picked sample of 14 candidates and presented as if it were the top. The
sampled numbers were correct; the claim "most frequent" was not, because the population was never
scanned.

Only **3** of 28 push-triggered non-scheduled workflows lack `paths` filters: `ci`, `deploy-pages`,
`protected-path-guard`. The other **25 already have them** — the estate is not naive about path
filtering, so "add path filters" is not the lever it looks like.

## Non-scheduled active workflows, measured (28 queried)
| class | workflows | detail |
|---|---|---|
| **NEVER_RAN** | 2 | `_dynamic-runner-template.yml`, `gha-scan-job.yml` — active, zero runs, ever |
| **ONE_OFF (one day)** | 7 | the `ops-ftp-*` / `ops-htaccess-audit` probes: 1-2 runs each, **all 2026-11-26** — a single debugging session |
| regular | 19 | e.g. `deploy-fte-events-json` 256, `f821-gate` 269, `deploy-fte-index` 285, `masking-policy-lint` 925, `ci` 1,528, `money-ready-registry-gate` 2,320 |

The seven `ops-ftp-*` probes are the clearest "keep enabled, zero harm, not part of the estate" case:
they cost nothing while idle and are forensics for a docroot problem that is already solved.

## Process failure worth more than the fix
The corpus protocol says: *"One collector per cycle owns the API quota... stop at 200 remaining."* I
ran 385-workflow listings, per-workflow run queries and log downloads in a single cycle and took the
quota to **0**. That is exactly the failure the rule exists to prevent, and it cost the ability to
revert my own bad change on demand. Next cycles must budget: count the calls before making them, and
reserve enough headroom to *undo* the last action, not just to perform it.
