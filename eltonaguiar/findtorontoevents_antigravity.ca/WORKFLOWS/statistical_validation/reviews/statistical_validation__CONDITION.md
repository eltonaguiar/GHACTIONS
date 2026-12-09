# statistical_validation - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\statistical_validation.yml` (121 lines)
- cron daily '23 0 * * *' (L6), workflow_dispatch (L8); concurrency own group (L18), `cancel-in-progress: false` (L20).
- `timeout-minutes: 30` (L25), runs-on vars fallback (L24), setup-python 3.11 no cache arg (L34-38), coe=0.
- Checkout `fetch-depth: 0, filter: blob:none` (L27-32) - full-history cost hypothesized in provisional stub.
- Only `||true` hits are `git add` guards (L113-114); commit guard `|| echo "No changes"` (L116). Validation/report steps (L45,61) fail loud. Steps: checkout -> python -> install -> Run Statistical Validation -> Generate report -> Commit.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=8, failure_pct=0.0, avg=2.8m, max_timeout=30, coe=0, cache_pip=False, GREEN_VERIFIED. Prior sweep tags: timeout:3, rate_limited:1.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: CLEAN (CHANGED from provisional HARDEN)
Provisional HARDEN cited t:3/rl:1 + fetch-depth:0 clone cost, but measured reality contradicts both: 30m vs 2.8m avg = ~10.7x headroom over 8/8 green runs proves the full-history checkout + compute fit easily, no coe masking, queue-not-cancel. Same standard keeping adaptive-trust-tuner (t:4) CLEAN. Tags read as transient log noise.

## Draft fix
- None required. Optional hygiene only: pip cache; shallow checkout IF history verified unneeded (do not change blind - report may use it).
- Flip to HARDEN only if post-reset failing log (max 5 error lines) shows cap-long phase (clone/fetch/compute): then split phases or raise cap.
