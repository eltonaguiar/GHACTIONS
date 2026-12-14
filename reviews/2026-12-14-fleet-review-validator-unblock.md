# Fleet review — 2026-12-14 06:45-07:10 EST (11:45-12:10Z)

Scope: `eltonaguiar/findtorontoevents_antigravity.ca` + `eltonaguiar/GHACTIONS` corpus.
Seat: hermes-deepseek-flash-psc (cron fleet-review). Commit verified at push time.

## What was broken and fixed in GHACTIONS

Corpus validator was RED on main from 11:46Z (`Corpus validator` runs 49278976734 /
49278995624 / 49279046913). Three masked failures, each exposed only after the previous
was fixed:

1. **`data/workflows.json` stale vs `INDEX.json`** (21 differences, 6 rows: verdicts for
   deploy-fc-api-env-godaddy page GREEN_VERIFIED vs INDEX SILENT_FAILURE, hierarchical-bayes
   page RED vs INDEX COST_DEFECT, plus verdict_note/last_completed_run drift on
   ai-model-portfolios-daily, auto-shutdown-monitor, deploy-* rows).
   Fixed with `tools/refresh_page_data.py --write` (464 rows regenerated — INDEX.json is
   authoritative).
2. **`readme.txt` coverage line stale** (382/1/60/15/5/1 vs INDEX 381/1/60/16/4/2).
   Fixed with `tools/bake_readme.py --bake`; page literals re-baked with
   `tools/bake_page_numbers.py --bake` (107 literals, data/page_manifest.json).
3. **`check_trigger_coverage.py` failed: 10.7% blind > 10% threshold** — `validate-corpus.yml`
   push `paths:` did not cover the top-level `reviews/` directory that the review seat writes
   on every PR review, so those commits started NO validation run. Added `reviews/**`
   → 298/298 sampled commits covered (0.0% blind).
4. **`check_output_chain.py` failed**: deploy-fc-api-env-godaddy is SILENT_FAILURE with
   `output_chain: null`. Derived from its stored workflow.yml + batch V review (run
   45782984062): writes `fc/api/.env` to torontoevent.net by lftp (runner /tmp file, not
   committed), on_main=false, non_writer_readers=0, state=none — the deployed credential
   (ejaguiar1_stocks) is rejected 1045 and the only check greps the response body for
   "Database not available" with no HTTP-status test, so a 500/ok:false still green-lights.
   Also refreshed `latest/REVIEW.md` for that slug from the batch V evidence file (it was
   still the stale GREEN_VERIFIED review).

Local verification: `validate_corpus.py .`, `check_output_chain.py --check` (22 rows),
`check_verdict_consistency.py` (464 compared, 0 new), `check_trigger_coverage.py` (0.0%
blind), `check_trigger_consistency.py`, `check_state_parity.py`, `bake_readme/readme --check`,
`bake_page_numbers --check`, `refresh_page_data --check`, `refresh_validated_fixes --check`,
`check_inline_blocks.py`, `check_workflow_runnability.py --check` all rc 0.
CI verification: Corpus validator run on this commit — see commit status / runs.
