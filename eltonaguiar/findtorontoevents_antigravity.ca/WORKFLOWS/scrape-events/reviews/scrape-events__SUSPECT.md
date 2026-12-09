# Review stub — scrape-events.yml

**Status:** SUSPECT — reviewed. **Verdict:** No schedule failure in last 100 schedule runs; healthy. Corpus 401/404 counts are per-source fetch noise inside green runs.

## YAML facts
- Triggers: `schedule` `58 4 * * *` + `58 3 * * *` (seasonal pair; `gate` job passes only the 23:58 America/Toronto occurrence), `workflow_dispatch`. No push trigger.
- Jobs `gate` + `scrape`: `timeout-minutes: 30` each. Permissions: `contents: write`, `actions: read`.
- Concurrency: `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`. Cache: none. `continue-on-error`: 0 (DB-sync step is warn-only by design).

## Evidence
- Last 10 schedule runs on `main` all `success` (daily 03:59 + 05:04 UTC pairs): 48233234297 (2026-12-09T05:04:36Z), 48225000683, 47991289500, 47983006694, 47753645909, 47746059723, 47611207428, 47605927290, 47481867157, 47476217551.
- Schedule scan `per_page=100`, non-success: 0 runs.
- Latest jobs: gate 148061969312 success, scrape 148061998379 success; `##[error]` count 0. First source-error lines (scraper logs and continues):
  - `[Eventbrite] Error fetching https://www.eventbrite.ca/d/canada--toronto/events/?page=1: 405 Client Error: Not Allowed`
  - `[BlogTO] Error fetching https://www.blogto.com/events/: 403 Client Error: Forbidden` (x4 date variants)
  - `[toronto.com] Error fetching ...: 429 Client Error: Too Many Requests` (x3)
  - `[ROM] Error fetching https://www.rom.on.ca/whats-on: 403 Client Error: Forbidden` (x3)
  - `[Casa Loma] Error fetching https://casaloma.ca/whats-on: 404 Client Error: Not Found` (9 `404 Client` lines in this job log)
- Hard gates in same log pass: `events.json: 15689 events`, `Validated scrape outputs: 15689 events mirrored to next/events.json`, `sofiaadelgiudice events in events.json: 11`.
- Ignored: push failure 48265948448 (2026-12-09T08:58:10Z) on `fix/ml-retrain-requirements-pin` — known 0-job conflict-marker phantom.

## Root cause / recovered
- External sources block or vanish (403/429/405 dominant in latest run; corpus `401:21 404:9` is the same class of per-source log lines). Scraper continues by design and the job's own validation gates pass.

## Disposition
- SUSPECT → healthy. No action.
