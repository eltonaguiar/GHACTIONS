# Review Stub — social-prediction-tracker.yml (CONDITION)

**Workflow:** `social-prediction-tracker.yml` — "Social Media Prediction Tracker"
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca
**Review date:** 2026-12-09
**Severity class:** CONDITION
**Flagged signature:** `401:910 timeout:7` (of ~97 window runs)
**Classification:** CLEAN

## Evidence

- **Recent runs (schedule):** last 10 schedule runs all `success` (48265641080, 48248388197, 48232217044, 48216960164, ... latest 2026-12-09T09:02Z).
- **Failing schedule runs in last ~400:** **0**. No failing run.

## Signature analysis

The large `401:910` count is **benign by design**: this workflow runs ~28 independent scrapers (Twitter, Reddit, TradingView, Kalshi, Polymarket, news APIs, KOL transcripts, etc.), and **almost every scraper step is marked `continue-on-error: true`**. HTTP 401 (unauthorized) responses from external third-party APIs (rate/auth limits on free tiers) are logged and swallowed without failing the run. These are expected external-API noise, not workflow failures.

## YAML configuration

- **Triggers:** schedule `55 */2 * * *`; `workflow_dispatch`.
- **Permissions:** `contents: write`.
- **Concurrency:** group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`.
- **Job timeout:** `timeout-minutes: 40`; Playwright-browsers step has `timeout-minutes: 12`.
- **Steps:** install deps, install Playwright + crawl4ai browsers, ~28 scraper steps (all `continue-on-error: true`), verify KOL consensus JSON (HF-P3 hygiene, not continue-on-error), price validator, export leaderboard, push to audit trail (continue-on-error), commit.

## Assessment

- **Signature real?** The 401 signature is **real but non-fatal** — it reflects per-scraper external API 401s that never fail the run. The `timeout:7` is not reproduced in current failing logs (job ceiling 40 min; observed runs ~5–10 min).
- **Current state:** green; 0 run-level failures.
- **Disposition:** keep. No action required. If external-API 401 coverage becomes a data-quality concern, track scrape yield separately rather than run status.
