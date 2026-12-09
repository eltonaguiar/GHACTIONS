# crypto-winner-scan.yml — PROVISIONAL review stub (offline, YAML-only)

## Classification
**HARDEN**

## Corpus evidence (corpus, NOT live — no gh calls this pass)
- Corpus verdict: PROVISIONAL_GREEN (last run success, no log review yet); sweep CLEAN_IN_WINDOW.
- 33 runs, 0% fail; every 6h at :02 plus weekly trigger; 2 logs held; last success 2026-12-08.
- CSV cross-check (`deep_dive_joined_2026-12-09.csv`): runs=33, failure_pct=0.0, minutes=33.0, avg_minutes=1.0, timeout=5, if_count=0, coe_count=3, cache_pip=False. Corpus note: "4/5 runs 0 winners; pair count 600+ claim vs 115 scanned; parse masking". The 0% failure rate is uninformative given the masking below.

## YAML facts (`.github/workflows/crypto-winner-scan.yml`)
- Crons: `'2 */6 * * *'` and `'2 3 * * 0'` (weekly self-learning) + `workflow_dispatch`.
- timeout-minutes: 5 (serial curl budgets 90s + 60s + 15s = 165s before overhead — tight if the API slows).
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: true.
- Cache pip: N (no setup-python at all; system `python3` + inline parsers only).
- continue-on-error count: 3 of 3 steps — every step masked. Each step also appends `|| true` to curl and swallows parse/API errors (`except: print('Parse error')`; `ok:false` only printed). The job therefore cannot go red on API outage, empty/garbage responses, or `ok:false`.
- Permissions: `contents: read` (least-privilege, good; all effects are via the external API).
- Steps/scripts: no local scripts — curl calls to `crypto_winners.php?action=scan|resolve|stats` with an inline `key=cryptoscan2026` in the URL query string (visible in logs), inline python3 JSON parsers.

## Assessment
Masking is total: green proves only that the runner survived. Title/count claims ("600+ pairs") are likewise unverifiable from this YAML. HARDEN on masking grounds (plus tight timeout, cancel-in-progress:true against a state-mutating resolve endpoint, key in URL).

## Draft fix
1. Remove `continue-on-error: true` from Scan and Resolve (and the `|| true` on their curls; add `set -o pipefail`); make parsers `sys.exit(1)` when `ok` is falsy or JSON unparseable. Leaderboard may stay soft or go too — but scan/resolve must be able to fail the job.
2. Raise timeout-minutes 5 → 10.
3. Set cancel-in-progress: false (resolve mutates server-side signal state; don't cancel mid-resolve) unless the endpoint is confirmed idempotent.
4. Move the API key out of the URL into a header/secret env var and rotate the exposed value.

Live run/log re-verification pending (API quota reset 10:44Z) — recheck: runs?per_page=3 schedule/main + latest job log grep.
