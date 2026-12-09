# Review stub — analyst-tracker.yml (CONDITION)

- **Repo / path:** `.github/workflows/analyst-tracker.yml`
- **Trigger:** schedule `15 */4 * * *` (scrape, every 4h) + `28 * * * *` (validate, hourly) + workflow_dispatch(mode)
- **Run volume:** 241 runs, 2.2 min avg, 541 min total
- **CONDITION signature:** `401: 513`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 5574 | 48166004171 | 2026-12-08 21:30 | schedule | completed | success |
| 5573 | 48154511308 | 2026-12-08 20:30 | schedule | completed | success |
| 5572 | 48152096843 | 2026-12-08 20:17 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **Two jobs:** `scrape-analysts` (25-min timeout, every 4h) and `validate-prices` (10-min timeout, hourly). Both have concurrency `group: workflow-ref`, `cancel-in-progress: false`.
- **cache:** setup-python `cache: pip` on both.
- **Auth for push/checkout:** `secrets.GH_PAT || github.token` on both jobs.
- **External API calls:** `run_analyst_scraper.py --validate`/`--seed-only` (via Crawl4AI browser; `python -m crawl4ai.install || true` with `continue-on-error: true`). This scrapes top crypto-analyst feeds (X/social/finance sites) — these are the likely source of recurring 401s (unauthenticated scraping of auth-gated endpoints).
- **Push:** commit then `git pull --rebase origin main || true` + single `safe_push.sh`; no retry loop.

## Classification: **HARDEN**
`401: 513` over 241 runs (~2.1 per run) is an extremely high, pervasive signature — the highest 401 rate in the batch. This is a recurring external-auth condition most plausibly from the analyst scraper hitting auth-gated/rate-gated endpoints that return 401 for unauthenticated requests, and/or an intermittently stale `GH_PAT` on checkout/push. The YAML has no retry/backoff on the scrape path and no obvious credential handling for the harvested sites. Recent runs are green, so the condition has eased, but the volume of 401s indicates a real, recurring external-auth fragility rather than a one-off.

## Recommended hardening
- Inspect scraper logs to identify which endpoints return 401; add per-target auth (API keys/tokens) or gracefully skip auth-gated sources instead of surfacing 401 into the run.
- Add retry-with-backoff + a non-fatal guard around the scrape step (it currently inherits the job default and can fail the run).
- Audit `GH_PAT` rotation/expiry (401 at push/checkout time) to separate GitHub-auth 401s from external-site 401s.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- Pervasive 401 count → HARDEN despite green recent runs.
