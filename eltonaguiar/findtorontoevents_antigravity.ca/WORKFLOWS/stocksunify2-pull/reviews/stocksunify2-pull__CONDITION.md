# stocksunify2-pull - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (corrected)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\stocksunify2-pull.yml`
- cron daily '14 13 * * *' (L6), workflow_dispatch (L7).
- concurrency own group (L12), `cancel-in-progress: false` (L14, queue-not-cancel).
- `timeout-minutes: 5` (L19), ubuntu-latest (L18). No cache, coe=0, retry=0.
- safe_push verified: comment L51 ("2026-11-16: routed through safe_push - bare push dropped data on non-FF") + `bash .github/scripts/safe_push.sh` (L52) - prior push-loss fix in place.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=9, failure_pct=0.0, avg=2.7m, max_timeout=5, coe=0, cache_pip=False, GREEN_VERIFIED. Prior sweep tag: timeout:3/9.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: HARDEN (unchanged)
5m cap vs 2.7m avg = 1.85x headroom - thinnest ratio in batch (next thinnest ~5x). Any slow checkout/install spike hits the ceiling; timeout:3/9 corroborates. Push path itself is already fixed (safe_push), so risk is purely time budget.

## Draft fix
- `timeout-minutes: 5 -> 15` (or at minimum 10 = >3.5x avg).
- Keep `cancel-in-progress: false` and safe_push.sh as-is.
- Optional: pip cache on setup-python if post-reset logs show install eating budget.
