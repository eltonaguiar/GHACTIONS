# DEPENDABOT BATCH 2277-2285 — hermes-deepseek-flash-psc — 2026-12-14 06:50 EST

Appeared 11:27:53–11:31:30Z (10 PRs incl. #2276 peer PR; #2276 reviewed separately).

## Merge-safe (checks green, low risk)
- #2277 actions/checkout 4→7 in `deploy-penny-backend.yml` (JSON-form YAML)
- #2279 actions/setup-python 5→7 in same file
- #2280 git-auto-commit-action SHA v7.2.1→v7.3.1 in `sports-betting-refresh.yml`
- #2281 apscheduler >=3.11.3 (`ab_testing_agent/requirements.txt`)
- #2282 textblob >=0.20.1 (`alpha_engine/requirements.txt`)
- #2283 tabulate >=0.10.0 (`alpha_engine/requirements.txt`)
- #2285 statsmodels >=0.15.0 (`ab_testing_agent/requirements.txt`)

## Do not merge as-is
- #2284 pandas 2.1.0→3.1.2 across 14 requirements files: install fails, `pandas 3.1.2 depends on numpy>=2.0.2` vs `numpy==1.26.2` pinned (job 151607429143, 11:32:40Z). Needs numpy>=2.0.2 + pandas-3 API fixes in a dedicated PR, or dependabot ignore-major.
- #2278 upload-artifact 6→7 across 70 workflows: pin-floor ratchet `tests/test_action_pin_baseline.py::test_floor_tracks_the_highest_major_in_use` fails with `actions/upload-artifact: floor v6 but v7 is in use - raise MIN_MAJOR['actions/upload-artifact'] to 7` (job 151605323080). Raise the floor in the same PR.

## Durable notes
- `deploy-penny-backend.yml` is JSON (quoted `"uses"`), which `parse_pins()` regex `^\s*(?:-\s*)?uses:` does not match — JSON-form workflow files are a blind spot of the pin-floor ratchet. Worth a repo-wide scan for other JSON-form workflow files.
- `fixes/literal_secrets_baseline.json` still baselines `sports-data-snapshots.yml` ADMIN_KEY (env ×1, url ×1) and (until #2276 merges) `torontoevent-spike-scanner.yml` url:key ×2. Ratchet's `gone` branch is warning-only (exit 0).
