# operator-review-today - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (CORRECTED coe)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\operator-review-today.yml`
- cron daily '19 7 * * *' (L28), workflow_dispatch (L29).
- concurrency own group `operator-review-today` (L34), `cancel-in-progress: false` (L41).
- `timeout-minutes: 25` (L46, comment: "90s generator + 4-min commit retry + buffer"), ubuntu-latest (L45). No cache.
- CORRECTION: CSV `coe_count=1` is a parser false positive counting the COMMENT at L81 (`# continue-on-error: a malformed seed SHOULD fail-loud...`). Anchored grep `^\s*continue-on-error:` = 0 actual. Steps are fail-loud (sanity-check L66, validate L87), safe_push commit L138.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=9, failure_pct=0.0, avg=2.3m, max_timeout=25, coe_count=1 (comment, see above), GREEN_VERIFIED. Prior sweep tags: timeout:3, rate_limited:2, 401:1.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: CLEAN (unchanged, strengthened)
25m vs 2.3m avg (~11x), own queue group, buffered commit retry, actual coe=0 fail-loud, 0% failures. Sweep tags read as log noise.

## Draft fix
- None now.
- Flip only if post-reset log (max 5 error lines) shows hard 401/429 step: audit GH_PAT/feed token + retry/backoff there. Timeout headroom needs no change. Optional: fix CSV parser to skip comment lines.
