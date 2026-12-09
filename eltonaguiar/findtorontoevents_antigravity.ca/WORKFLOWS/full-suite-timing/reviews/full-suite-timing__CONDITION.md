# full-suite-timing — CLEAN (re-verified, no change)

**Final classification: CLEAN** (unchanged from prior stub; no marker claim was made here)

## Corrected YAML facts (`.github/workflows/full-suite-timing.yml`, 134 lines)
- Name: `Full Suite Timing (non-blocking)`; cron `'38 9 * * *'` (deliberately non-:00, per `gha_stagger_minute_zero.py`) + `workflow_dispatch` (`budget_seconds` input, default 1440)
- Concurrency: group `full-suite-timing` (deliberately NOT workflow-ref group), `cancel-in-progress: false`
- Permissions: `contents: read`; job timeout 40 min, `ubuntu-latest`
- `continue-on-error: true` at job level (L62) and timing step (L93) — **by design**: header L15–18 states it is a measurement, not a gate; non-zero measurement emits `::warning title=full-suite-timing::...` (L107) and step still `exit 0`
- No push trigger; installs `pytest>=7,<9` + `requirements.txt`; hard stop `timeout 1500`; uploads log+JSON `if: always()`, retention 30d; checkout@v6/setup-python@v6, no pip cache
- Targeted marker grep: 0 hits (consistent with prior stub "No merge conflicts")

## Evidence
- CSV: Q4, 4 runs, 0.0% failure, avg 6.0 min, `GREEN_VERIFIED`, max_timeout 40, coe=3 (incl. comments).
- GitHub runs **unverified this pass** (403 probe 10:22Z, reset 10:44Z; stopped) — prior CLEAN evidence was YAML-only and still holds against real YAML.

## Draft fix
- None required. Optional: `cache: 'pip'` on setup-python to cut install time; keep non-blocking semantics unchanged (adding a gate would contradict header decision 2026-12-08).
