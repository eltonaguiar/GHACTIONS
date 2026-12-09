# fetch-movies-v3.yml — PROVISIONAL review stub (offline, YAML-only)

## Classification
**PROVISIONAL_CLEAN_YAML_ONLY**

## Corpus evidence (corpus, NOT live — no gh calls this pass)
- Corpus verdict: PROVISIONAL_GREEN (last run success, no log review yet); sweep CLEAN_IN_WINDOW.
- 27 runs; daily 09:03; last success 2026-12-08.
- CSV cross-check (`deep_dive_joined_2026-12-09.csv`): runs=27, failure_pct=0.0, minutes=31.0, avg_minutes=1.1, timeout=20, if_count=0, coe_count=1, cache_pip=False. Corpus note: "recent window contains failures; pending log re-check" (generic template; YAML comments document the earlier 07:0x UTC MySQL-window failures that motivated the 09:03 move).

## YAML facts (`.github/workflows/fetch-movies-v3.yml`)
- Cron: `'3 9 * * *'` (daily 09:03 UTC, deliberately outside the shared host's nightly MySQL window) + `workflow_dispatch` (inputs: type/pages/mode).
- timeout-minutes: 20 (≈18× corpus avg 1.1 min — not undersized).
- Concurrency: group `movies-database-refresh`, cancel-in-progress: false, `queue: max` — YAML comment records the 2026-12-08 measurement that default `queue: single` silently dropped queued triggers across the four group members; this file already carries the fix.
- Cache pip: N (`setup-python@v6`, python 3.12, no cache; no pip install — refresh script presumably stdlib).
- continue-on-error count: 1, on the diagnostic oracle-fingerprint step only (explicitly "never fatal"); the authority step below is unmasked. Justified, not masking.
- Permissions: `contents: read` (effects are external DB refreshes via `MS2_SYNC_KEY` secret).
- Steps/scripts: checkout → setup-python → fingerprint `MOVIESHOWS3/log/api_status.php` (OPTIONS/GET on both hosts) → `python3 tools/run_movies_refresh.py --type "$CONTENT_TYPE" --pages "$PAGES" --mode "$MODE"`.

## Assessment
No hardening trigger: the single coe is a labelled diagnostic, the real step can fail the job, concurrency correctly serialises without cancelling or dropping queued runs, timeout is ample.

## Draft fix
None required.

Live run/log re-verification pending (API quota reset 10:44Z) — recheck: runs?per_page=3 schedule/main + latest job log grep.
